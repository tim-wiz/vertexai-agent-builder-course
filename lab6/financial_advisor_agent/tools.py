"""Agent tools for Financial Advisor.

Simple is better than complex.
Explicit is better than implicit.
"""

import os
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.tools.agent_tool import AgentTool
from .auth import create_authenticated_client, create_a2a_client_factory


def create_bear_remote_agent() -> RemoteA2aAgent:
    """Create remote connection to Bear Agent.

    Returns:
        RemoteA2aAgent: Bear Agent proxy for risk analysis

    Raises:
        ValueError: If BEAR_ENDPOINT not set
    """
    bear_endpoint = os.environ.get("BEAR_ENDPOINT")

    if not bear_endpoint:
        raise ValueError(
            "BEAR_ENDPOINT environment variable must be set. "
            "Should point to deployed Bear Agent A2A endpoint."
        )

    # Create authenticated client and factory for Agent Engine
    authenticated_client = create_authenticated_client()
    a2a_client_factory = create_a2a_client_factory(authenticated_client)

    return RemoteA2aAgent(
        name="bear_risk_analyst",
        description="Analyzes risks and warning signals",
        agent_card=bear_endpoint,
        httpx_client=authenticated_client,
        a2a_client_factory=a2a_client_factory,
    )


def create_bull_remote_agent() -> RemoteA2aAgent:
    """Create remote connection to Bull Agent.

    Returns:
        RemoteA2aAgent: Bull Agent proxy for opportunity analysis

    Raises:
        ValueError: If BULL_ENDPOINT not set
    """
    bull_endpoint = os.environ.get("BULL_ENDPOINT")

    if not bull_endpoint:
        raise ValueError(
            "BULL_ENDPOINT environment variable must be set. "
            "Should point to deployed Bull Agent A2A endpoint."
        )

    # Create authenticated client and factory for Agent Engine
    authenticated_client = create_authenticated_client()
    a2a_client_factory = create_a2a_client_factory(authenticated_client)

    return RemoteA2aAgent(
        name="bull_market_analyst",
        description="Identifies growth opportunities and bullish patterns",
        agent_card=bull_endpoint,
        httpx_client=authenticated_client,
        a2a_client_factory=a2a_client_factory,
    )


def create_bear_tool() -> AgentTool:
    """Create Bear Agent tool.

    Returns:
        AgentTool: Wrapped Bear Agent for risk analysis
    """
    bear_remote = create_bear_remote_agent()
    return AgentTool(agent=bear_remote)


def create_bull_tool() -> AgentTool:
    """Create Bull Agent tool.

    Returns:
        AgentTool: Wrapped Bull Agent for opportunity analysis
    """
    bull_remote = create_bull_remote_agent()
    return AgentTool(agent=bull_remote)
