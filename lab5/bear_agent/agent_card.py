"""Bear Agent Card - A2A agent capability advertisement.

Explicit is better than implicit.
"""

from a2a.types import AgentSkill
from vertexai.preview.reasoning_engines.templates.a2a import create_agent_card


def create_bear_agent_card():
    """Create A2A Agent Card for Bear Risk Analyst."""

    skills = [
        AgentSkill(
            id="risk_analysis",
            name="Risk Factor Scanner",
            description="Identifies potential downside catalysts and risk factors",
            tags=["Risk-Analysis", "Market-Analysis"],
            examples=[
                "What are the key risks for NVDA?",
                "Analyze downside catalysts for tech stocks",
            ],
        ),
        AgentSkill(
            id="divergence_detection",
            name="Divergence Detection",
            description="Finds bearish divergences and technical weakness signals",
            tags=["Technical-Analysis", "Divergence"],
            examples=[
                "Find bearish divergences in AAPL",
            ],
        ),
        AgentSkill(
            id="exit_signals",
            name="Exit Signal Monitoring",
            description="Tracks distribution patterns and exit signals",
            tags=["Exit-Strategy", "Risk-Management"],
            examples=[
                "Monitor exit signals for NVDA",
            ],
        ),
    ]

    return create_agent_card(
        agent_name="Bear Risk Analyst",
        description=(
            "A cautious risk analyst powered by Google ADK, "
            "focused on identifying downside catalysts and warning signals."
        ),
        skills=skills,
    )
