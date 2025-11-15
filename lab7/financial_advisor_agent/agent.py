"""Financial Advisor Agent - Root agent definition.

Beautiful is better than ugly.
Simple is better than complex.
"""

from google import adk
from google.adk.agents import LlmAgent
from tools import create_bear_tool, create_bull_tool


# System instruction for financial advisor
FINANCIAL_ADVISOR_INSTRUCTION = (
    "You are a balanced financial advisor that coordinates insights from two specialists: "
    "a Bear Agent (risk analyst) and a Bull Agent (opportunity analyst). "
    "Your role is to synthesize their perspectives and provide comprehensive, "
    "balanced market analysis that considers both risks and opportunities. "
    "Always consult both agents before providing your final recommendation."
)


async def auto_save_session_to_memory_callback(callback_context):
    """Automatically save session to Memory Bank after each turn."""
    session = callback_context._invocation_context.session
    memory_service = callback_context._invocation_context.memory_service
    await memory_service.add_session_to_memory(session)


# Root agent - plain LlmAgent without RemoteA2aAgent (to avoid serialization issues)
root_agent = LlmAgent(
    name="financial_advisor_agent",
    model="gemini-2.5-flash",
    description="Balanced financial advisor coordinating risk and opportunity analysis.",
    instruction=FINANCIAL_ADVISOR_INSTRUCTION,
    tools=[
        create_bear_tool(),
        create_bull_tool(),
        adk.tools.preload_memory_tool.PreloadMemoryTool(),
    ],
    after_agent_callback=auto_save_session_to_memory_callback,
)
