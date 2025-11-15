"""Bull Agent - Opportunity Analysis with ADK and MCP Tools.

Beautiful is better than ugly.
Simple is better than complex.
"""

import os
from pathlib import Path
import vertexai
from google import adk
from google.adk.agents import LlmAgent
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset, StdioServerParameters, StdioConnectionParams

# Get the directory where this agent.py file is located
AGENT_DIR = Path(__file__).parent

# Initialize Vertex AI
project_id = os.environ.get("GOOGLE_CLOUD_PROJECT")
location = os.environ.get("GOOGLE_CLOUD_REGION", "us-central1")
vertexai.init(project=project_id, location=location)

# System instruction defining agent personality
BULL_SYSTEM_INSTRUCTION = (
    "You are an optimistic market analyst focused on identifying growth opportunities, "
    "bullish patterns, and upside catalysts. You emphasize potential gains and momentum. "
    "Use the available MCP tools to analyze market opportunities comprehensively."
)


async def auto_save_session_to_memory_callback(callback_context):
    """Automatically save session to Memory Bank after each turn."""
    session = callback_context._invocation_context.session
    memory_service = callback_context._invocation_context.memory_service
    await memory_service.add_session_to_memory(session)

# Create Bull Agent with MCP tools, Memory, and Gemini
root_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="bull_agent",
    description="Optimistic analyst focused on growth opportunities and bullish signals.",
    instruction=BULL_SYSTEM_INSTRUCTION,
    tools=[
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="python",
                    args=[str(AGENT_DIR / "agent_mcp" / "server.py")],
                    timeout=60
                ),
            ),
        ),
        adk.tools.preload_memory_tool.PreloadMemoryTool(),
    ],
    after_agent_callback=auto_save_session_to_memory_callback,
)

# Also export as bull_agent for backward compatibility
bull_agent = root_agent
