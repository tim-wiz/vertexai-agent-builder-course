"""Bull Agent Card - A2A agent capability advertisement.

Explicit is better than implicit.
"""

from a2a.types import AgentSkill
from vertexai.preview.reasoning_engines.templates.a2a import create_agent_card


def create_bull_agent_card():
    """Create A2A Agent Card for Bull Market Analyst."""

    skills = [
        AgentSkill(
            id="breakout_patterns",
            name="Breakout Pattern Finder",
            description="Identifies bullish breakout patterns and technical setups",
            tags=["Technical-Analysis", "Breakouts"],
            examples=[
                "Find breakout patterns in NVDA",
                "Identify bullish technical setups in tech stocks",
            ],
        ),
        AgentSkill(
            id="momentum_screening",
            name="Momentum Screener",
            description="Screens for stocks with strong bullish momentum",
            tags=["Momentum", "Screening"],
            examples=[
                "Screen for high momentum tech stocks",
            ],
        ),
        AgentSkill(
            id="entry_signals",
            name="Entry Signal Detector",
            description="Identifies optimal entry points and accumulation patterns",
            tags=["Entry-Strategy", "Timing"],
            examples=[
                "Find entry signals for AAPL",
            ],
        ),
    ]

    return create_agent_card(
        agent_name="Bull Market Analyst",
        description=(
            "An optimistic market analyst powered by Google ADK, "
            "focused on identifying growth opportunities and bullish catalysts."
        ),
        skills=skills,
    )
