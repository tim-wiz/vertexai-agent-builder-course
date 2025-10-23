"""Bull Agent - Opportunity Analysis with ADK and Gemini.

Beautiful is better than ugly.
Simple is better than complex.
"""

from google.adk.agents import LlmAgent

# System instruction defining agent personality
BULL_SYSTEM_INSTRUCTION = (
    "You are an optimistic market analyst focused on identifying growth opportunities, "
    "bullish patterns, and upside catalysts. You emphasize potential gains and momentum. "
    "Provide comprehensive market opportunity analysis."
)

# Create Bull Agent with ADK and Gemini
# For ADK Web compatibility, export as root_agent
root_agent = LlmAgent(
    name="bull_agent",
    model="gemini-2.5-flash",
    description="Optimistic analyst focused on growth opportunities and bullish signals.",
    instruction=BULL_SYSTEM_INSTRUCTION,
)

# Also export as bull_agent for backward compatibility
bull_agent = root_agent
