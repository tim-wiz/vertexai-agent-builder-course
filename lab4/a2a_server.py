"""A2A server infrastructure for local testing.

Simple is better than complex.
Flat is better than nested.
"""

import asyncio
import os
import threading
import time
import uvicorn
import vertexai
from dotenv import load_dotenv
from a2a.server.apps import A2AStarletteApplication
from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import TransportProtocol
from google.adk import Runner
from google.adk.sessions import InMemorySessionService
from google.adk.a2a.executor.a2a_agent_executor import A2aAgentExecutor, A2aAgentExecutorConfig

# Load environment variables from .env file
load_dotenv()


def create_adk_a2a_server(agent, agent_card):
    """Create an A2A server for an ADK agent.

    This wraps an ADK agent with A2A protocol handling, making it
    accessible via HTTP endpoints that follow the A2A specification.

    Args:
        agent: The ADK agent instance (LlmAgent)
        agent_card: The A2A AgentCard describing the agent's capabilities

    Returns:
        A2AStarletteApplication instance ready to serve via uvicorn
    """
    # Create ADK Runner for the agent
    # The Runner manages agent execution, sessions, and artifacts
    runner = Runner(
        app_name=agent.name,
        agent=agent,
        session_service=InMemorySessionService(),  # Manages conversation state
    )

    # Configure A2A agent executor
    # This bridges ADK agents with the A2A protocol
    config = A2aAgentExecutorConfig()
    executor = A2aAgentExecutor(runner=runner, config=config)

    # Create A2A request handler
    # Handles incoming A2A protocol requests (message:send, get_task, etc.)
    request_handler = DefaultRequestHandler(
        agent_executor=executor,
        task_store=InMemoryTaskStore(),  # Stores task state
    )

    # Create and return A2A Starlette application
    # This is the ASGI app that uvicorn will serve
    return A2AStarletteApplication(
        agent_card=agent_card,
        http_handler=request_handler
    )


async def run_agent_server(agent, agent_card, port):
    """Run a single agent as an A2A server on the specified port."""
    app = create_adk_a2a_server(agent, agent_card)

    # Configure uvicorn server
    config = uvicorn.Config(
        app.build(),  # Build the ASGI application
        host='127.0.0.1',  # localhost
        port=port,
        log_level='info',  # Show more logs for debugging
        loop='none',  # Use the current event loop
    )

    server = uvicorn.Server(config)
    await server.serve()


async def start_a2a_servers():
    """Start both Bear and Bull agents as A2A servers."""
    # Initialize Vertex AI
    project = os.environ.get("GOOGLE_CLOUD_PROJECT")
    location = os.environ.get("GOOGLE_CLOUD_LOCATION", "us-central1")

    if not project:
        raise ValueError(
            "GOOGLE_CLOUD_PROJECT environment variable must be set. "
            "Check your .env file."
        )

    vertexai.init(project=project, location=location)

    from bear_agent.agent import bear_agent
    from bear_agent.agent_card import create_bear_agent_card
    from bull_agent.agent import bull_agent
    from bull_agent.agent_card import create_bull_agent_card

    # Create agent cards
    bear_agent_card = create_bear_agent_card()
    bull_agent_card = create_bull_agent_card()

    # Configure for local testing
    bear_agent_card.url = "http://localhost:8001"
    bear_agent_card.preferred_transport = TransportProtocol.jsonrpc

    bull_agent_card.url = "http://localhost:8002"
    bull_agent_card.preferred_transport = TransportProtocol.jsonrpc

    # Create tasks for both servers (both ADK agents)
    tasks = [
        asyncio.create_task(
            run_agent_server(bear_agent, bear_agent_card, 8001)
        ),
        asyncio.create_task(
            run_agent_server(bull_agent, bull_agent_card, 8002)
        ),
    ]

    # Give servers time to start
    await asyncio.sleep(2)

    print("   ✓ Bear Agent A2A server: http://127.0.0.1:8001 (ADK)")
    print("   ✓ Bull Agent A2A server: http://127.0.0.1:8002 (ADK)")

    # Keep servers running
    try:
        await asyncio.gather(*tasks)
    except KeyboardInterrupt:
        print("Shutting down A2A servers...")


def run_servers_in_background():
    """Run A2A servers in a background thread."""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(start_a2a_servers())
