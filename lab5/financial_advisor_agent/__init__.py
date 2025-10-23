"""Financial Advisor Agent - Coordinates Bear and Bull agents via A2A protocol.

Simple is better than complex.
"""

from .agent import root_agent
from .tools import create_bear_tool, create_bull_tool

__all__ = ["root_agent", "create_bear_tool", "create_bull_tool"]
