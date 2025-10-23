"""Bull Agent - Opportunity Analysis.

Simple is better than complex.
"""

from .agent import root_agent, bull_agent
from .agent_card import create_bull_agent_card
from .agent_executor import BullAgentExecutor

__all__ = ["root_agent", "bull_agent", "create_bull_agent_card", "BullAgentExecutor"]
