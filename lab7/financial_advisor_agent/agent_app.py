"""AdkApp wrapper for Financial Advisor Agent deployment.

Wraps the root agent with session and memory services for Agent Engine.
"""

import os
import vertexai
from vertexai.preview.reasoning_engines import AdkApp
from agent import root_agent


# Get configuration from environment
GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
GOOGLE_CLOUD_LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
GOOGLE_AGENT_ENGINE_ID = os.getenv("GOOGLE_CLOUD_AGENT_ENGINE_ID")

# Initialize Vertex AI
if GOOGLE_CLOUD_PROJECT and GOOGLE_CLOUD_LOCATION:
    vertexai.init(project=GOOGLE_CLOUD_PROJECT, location=GOOGLE_CLOUD_LOCATION)


# Session service builder for deployment
def session_service_builder():
    """Create VertexAI session service for production."""
    from google.adk.sessions import VertexAiSessionService
    return VertexAiSessionService(
        project=GOOGLE_CLOUD_PROJECT,
        location=GOOGLE_CLOUD_LOCATION
    )


# Memory service builder for deployment
def memory_service_builder():
    """Create VertexAI memory bank service for production."""
    from google.adk.memory import VertexAiMemoryBankService
    return VertexAiMemoryBankService(
        project=GOOGLE_CLOUD_PROJECT,
        location=GOOGLE_CLOUD_LOCATION,
        agent_engine_id=GOOGLE_AGENT_ENGINE_ID
    )


# AdkApp instance for Agent Engine deployment
agent_app = AdkApp(
    agent=root_agent,
    session_service_builder=session_service_builder,
    memory_service_builder=memory_service_builder,
    enable_tracing=True,
)
