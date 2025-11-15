"""Agent tools for Financial Advisor.

Simple is better than complex.
Explicit is better than implicit.
"""

import os
import httpx
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.tools.agent_tool import AgentTool
from a2a.client.client import ClientConfig as A2AClientConfig
from a2a.client.client_factory import ClientFactory as A2AClientFactory
from a2a.types import TransportProtocol as A2ATransport
from auth import GoogleAuthRefresh


class SerializableRemoteA2aAgent(RemoteA2aAgent):
    """RemoteA2aAgent that creates httpx client and factory lazily to avoid serialization issues."""

    async def _ensure_httpx_client(self) -> httpx.AsyncClient:
        """Ensure httpx client exists, creating it if needed in the current event loop."""
        if self._httpx_client is None:
            # Create client in the current event loop with authentication
            # This client will be used for both agent card resolution AND A2A calls
            self._httpx_client = httpx.AsyncClient(
                timeout=60,
                headers={'Content-Type': 'application/json'},
                auth=GoogleAuthRefresh(scopes=['https://www.googleapis.com/auth/cloud-platform'])
            )
            # Mark that we created it so cleanup happens properly
            self._httpx_client_needs_cleanup = True
        return self._httpx_client

    async def _ensure_a2a_client_factory(self) -> A2AClientFactory:
        """Ensure A2A client factory exists, creating it if needed."""
        if self._a2a_client_factory is None:
            # Ensure httpx client exists first
            await self._ensure_httpx_client()

            # Create A2A client factory with the authenticated httpx client
            client_config = A2AClientConfig(
                httpx_client=self._httpx_client,
                supported_transports=[A2ATransport.http_json, A2ATransport.jsonrpc],
                use_client_preference=True,
            )
            self._a2a_client_factory = A2AClientFactory(config=client_config)
        return self._a2a_client_factory


def create_bear_remote_agent() -> RemoteA2aAgent:
    """Create remote connection to Bear Agent.

    Returns:
        SerializableRemoteA2aAgent: Bear Agent proxy for risk analysis

    Raises:
        ValueError: If BEAR_ENDPOINT not set
    """
    bear_endpoint = os.environ.get("BEAR_ENDPOINT")

    if not bear_endpoint:
        raise ValueError(
            "BEAR_ENDPOINT environment variable must be set. "
            "Should point to deployed Bear Agent A2A endpoint."
        )

    # Don't pass httpx_client or a2a_client_factory - will be created lazily
    return SerializableRemoteA2aAgent(
        name="bear_risk_analyst",
        description="Analyzes risks and warning signals",
        agent_card=bear_endpoint,
    )


def create_bull_remote_agent() -> RemoteA2aAgent:
    """Create remote connection to Bull Agent.

    Returns:
        SerializableRemoteA2aAgent: Bull Agent proxy for opportunity analysis

    Raises:
        ValueError: If BULL_ENDPOINT not set
    """
    bull_endpoint = os.environ.get("BULL_ENDPOINT")

    if not bull_endpoint:
        raise ValueError(
            "BULL_ENDPOINT environment variable must be set. "
            "Should point to deployed Bull Agent A2A endpoint."
        )

    # Don't pass httpx_client or a2a_client_factory - will be created lazily
    return SerializableRemoteA2aAgent(
        name="bull_market_analyst",
        description="Identifies growth opportunities and bullish patterns",
        agent_card=bull_endpoint,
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
