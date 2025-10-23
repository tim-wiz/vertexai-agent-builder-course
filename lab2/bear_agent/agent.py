"""Bear Agent - Risk Analysis with ADK and Gemini.

Beautiful is better than ugly.
Simple is better than complex.
"""

from google.adk.agents import LlmAgent

# System instruction defining agent personality
BEAR_SYSTEM_INSTRUCTION = (
    "You are a cautious risk analyst focused on identifying potential downside catalysts, "
    "warning signals, and protective strategies. You prioritize capital preservation and "
    "provide thorough risk assessments for market positions."
)

# Create Bear Agent with ADK and Gemini
# For ADK Web compatibility, export as root_agent
root_agent = LlmAgent(
    name="bear_agent",
    model="gemini-2.5-flash",
    description="Cautious analyst focused on risk analysis and warning signals.",
    instruction=BEAR_SYSTEM_INSTRUCTION,
)

# Also export as bear_agent for backward compatibility
bear_agent = root_agent
