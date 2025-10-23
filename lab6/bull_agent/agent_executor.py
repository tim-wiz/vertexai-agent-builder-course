"""Bull Agent Executor - A2A integration for deployment.

Flat is better than nested.
Readability counts.
"""

from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.server.tasks import TaskUpdater
from a2a.types import TaskState, TextPart, UnsupportedOperationError
from a2a.utils import new_agent_text_message
from a2a.utils.errors import ServerError


class BullAgentExecutor(AgentExecutor):
    """Agent executor for Bull Agent."""

    def __init__(self):
        self.agent = None
        self.runner = None
        # Cache to map A2A context_id -> Vertex AI session_id for multi-turn conversations
        self.session_cache = {}

    def _init_agent(self):
        """Lazy initialization of the Bull Agent and ADK Runner with VertexAI services."""
        if self.agent is None:
            from agent import bull_agent
            import vertexai
            import os

            project_id = os.environ.get("GOOGLE_CLOUD_PROJECT")
            location = os.environ.get("GOOGLE_CLOUD_REGION", "us-central1")

            vertexai.init(project=project_id, location=location)

            self.agent = bull_agent

        if self.runner is None:
            from google.adk import Runner
            from google.adk.sessions import VertexAiSessionService
            from google.adk.memory import VertexAiMemoryBankService
            import os

            project_id = os.environ.get("GOOGLE_CLOUD_PROJECT")
            location = os.environ.get("GOOGLE_CLOUD_REGION", "us-central1")
            agent_engine_id = os.environ.get("AGENT_ENGINE_ID")

            # VertexAI services with agent_engine_id from environment
            session_service = VertexAiSessionService(
                project=project_id,
                location=location,
                agent_engine_id=agent_engine_id,
            )
            memory_service = VertexAiMemoryBankService(
                project=project_id,
                location=location,
                agent_engine_id=agent_engine_id,
            )

            # Use agent name as app_name - session service will use agent_engine_id internally
            self.runner = Runner(
                app_name=self.agent.name,
                agent=self.agent,
                session_service=session_service,
                memory_service=memory_service,
            )

    async def cancel(self, context: RequestContext, event_queue: EventQueue):
        raise ServerError(error=UnsupportedOperationError())

    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        """Execute Bull Agent analysis."""

        if self.agent is None:
            self._init_agent()

        if not context.message:
            return

        user_id = (
            context.message.metadata.get("user_id")
            if context.message and context.message.metadata
            else "a2a_user"
        )

        updater = TaskUpdater(event_queue, context.task_id, context.context_id)

        if not hasattr(context, "current_task") or not context.current_task:
            await updater.submit()

        await updater.start_work()

        query = context.get_user_input()

        try:
            await updater.update_status(
                TaskState.working,
                message=new_agent_text_message("Analyzing opportunities..."),
            )

            from google.genai import types

            # Get or create session for this A2A context to support multi-turn conversations
            # We cache the mapping from A2A context_id to Vertex AI session_id
            if context.context_id in self.session_cache:
                session_id = self.session_cache[context.context_id]
                # Note: We don't need to call get_session, just reuse the session_id
                # The session service will handle retrieving the conversation history
            else:
                # Create new session - Vertex AI will generate a valid session resource name
                session = await self.runner.session_service.create_session(
                    app_name=self.runner.app_name,
                    user_id=user_id,
                )
                session_id = session.id
                # Cache the session_id for this A2A context
                self.session_cache[context.context_id] = session_id

            content = types.Content(role="user", parts=[types.Part(text=query)])

            final_event = None
            async for event in self.runner.run_async(
                session_id=session_id, user_id=user_id, new_message=content
            ):
                if event.is_final_response():
                    final_event = event

            if final_event and final_event.content and final_event.content.parts:
                response_text = "".join(
                    part.text
                    for part in final_event.content.parts
                    if hasattr(part, "text") and part.text
                )
                if response_text:
                    await updater.add_artifact(
                        [TextPart(text=response_text)],
                        name="opportunity_analysis",
                    )
                    await updater.complete()
                    return

            await updater.update_status(
                TaskState.failed,
                message=new_agent_text_message("Failed to generate response."),
                final=True,
            )

        except Exception as e:
            await updater.update_status(
                TaskState.failed,
                message=new_agent_text_message(f"Analysis failed: {str(e)}"),
                final=True,
            )
