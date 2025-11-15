"""Authentication utilities for Agent Engine connections.

Simple is better than complex.
"""

import httpx
from google.auth import default
from google.auth.credentials import Credentials
from google.auth.transport.requests import Request as AuthRequest
from a2a.client.client import ClientConfig as A2AClientConfig
from a2a.client.client_factory import ClientFactory as A2AClientFactory
from a2a.types import TransportProtocol as A2ATransport


class GoogleAuth(httpx.Auth):
    """Custom httpx Auth class for Google Cloud authentication."""

    def __init__(self) -> None:
        # Get default credentials for the current environment
        self.credentials: Credentials
        self.project: str | None
        self.credentials, self.project = default(
            scopes=["https://www.googleapis.com/auth/cloud-platform"]
        )
        self.auth_request = AuthRequest()

    def auth_flow(self, request: httpx.Request):
        """Add Authorization header to request."""
        # Refresh credentials if expired
        if not self.credentials.valid:
            self.credentials.refresh(self.auth_request)

        # Add Authorization header
        request.headers["Authorization"] = f"Bearer {self.credentials.token}"
        yield request


class GoogleAuthRefresh(httpx.Auth):
    """Google Cloud Auth with refresh - for serializable agents."""

    def __init__(self, scopes=None):
        self.scopes = scopes or ["https://www.googleapis.com/auth/cloud-platform"]
        self.credentials = None
        self.auth_request = None

    def auth_flow(self, request: httpx.Request):
        """Add Authorization header to request with lazy credential initialization."""
        # Lazy initialize credentials
        if self.credentials is None:
            self.credentials, _ = default(scopes=self.scopes)
            self.auth_request = AuthRequest()

        # Refresh credentials if needed
        if not self.credentials.valid:
            self.credentials.refresh(self.auth_request)

        # Add Authorization header
        request.headers["Authorization"] = f"Bearer {self.credentials.token}"
        yield request


def create_authenticated_client() -> httpx.AsyncClient:
    """Create authenticated httpx client for Agent Engine communication.

    Returns:
        httpx.AsyncClient: Authenticated HTTP client
    """
    return httpx.AsyncClient(
        timeout=120,
        auth=GoogleAuth(),
    )


def create_a2a_client_factory(httpx_client: httpx.AsyncClient) -> A2AClientFactory:
    """Create A2A client factory with authentication.

    Args:
        httpx_client: Authenticated httpx client

    Returns:
        A2AClientFactory: Configured client factory
    """
    client_config = A2AClientConfig(
        httpx_client=httpx_client,
        streaming=False,
        polling=False,
        supported_transports=[A2ATransport.http_json],
    )
    return A2AClientFactory(config=client_config)
