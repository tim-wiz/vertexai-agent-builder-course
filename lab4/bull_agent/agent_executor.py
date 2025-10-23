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

    def _init_agent(self):
        """Lazy initialization of the Bull Agent and ADK Runner."""
        if self.agent is None:
            from .agent import bull_agent
            from google.adk.models.lite_llm import litellm
            import vertexai
            import os

            project_id = os.environ.get("GOOGLE_CLOUD_PROJECT")
            location = os.environ.get("GOOGLE_CLOUD_REGION", "us-central1")

            vertexai.init(project=project_id, location=location)

            litellm.vertex_project = os.environ.get("GOOGLE_CLOUD_PROJECT")
            litellm.vertex_location = "global"

            self.agent = bull_agent

        if self.runner is None:
            from google.adk import Runner
            from google.adk.sessions import InMemorySessionService
            from google.adk.memory.in_memory_memory_service import InMemoryMemoryService

            self.runner = Runner(
                app_name=self.agent.name,
                agent=self.agent,
                session_service=InMemorySessionService(),
                memory_service=InMemoryMemoryService(),
            )

    async def cancel(self, context: RequestContext, event_queue: EventQueue):
        raise ServerError(error=UnsupportedOperationError())

    async def execute(self, context: RequestContext, event_queue: EventQueue) -> None:
        """Execute Bull Agent analysis."""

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
                message=new_agent_text_message("Analyzing opportunities...")
            )

            from google.genai import types

            session = await self.runner.session_service.get_session(
                app_name=self.runner.app_name,
                user_id=user_id,
                session_id=context.context_id,
            ) or await self.runner.session_service.create_session(
                app_name=self.runner.app_name,
                user_id=user_id,
                session_id=context.context_id,
            )

            content = types.Content(role="user", parts=[types.Part(text=query)])

            final_event = None
            async for event in self.runner.run_async(
                session_id=session.id,
                user_id=user_id,
                new_message=content
            ):
                if event.is_final_response():
                    final_event = event

            if final_event and final_event.content and final_event.content.parts:
                response_text = "".join(
                    part.text for part in final_event.content.parts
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
                final=True
            )

        except Exception as e:
            await updater.update_status(
                TaskState.failed,
                message=new_agent_text_message(f"Analysis failed: {str(e)}"),
                final=True,
            )
