"""Deploy Bear Agent to Vertex AI Agent Engine.

Simple is better than complex.
"""

import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv
import vertexai
from vertexai import agent_engines
from vertexai.preview.reasoning_engines import A2aAgent
from a2a.types import TransportProtocol

# Configure logging to see deployment progress
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Add parent directory to path for imports when running as script
if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent))

from agent_card import create_bear_agent_card
from agent_executor import BearAgentExecutor

# Load environment variables
load_dotenv()


def deploy_bear_agent():
    """Deploy Bear Agent to Vertex AI Agent Engine with VertexAI Session/Memory."""
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
    location = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
    staging_bucket = os.getenv("BUCKET_URI")

    if not all([project_id, staging_bucket]):
        raise ValueError("Set GOOGLE_CLOUD_PROJECT and BUCKET_URI in .env")

    # Use client interface for config-based deployment
    client = vertexai.Client(project=project_id, location=location)

    print("=" * 60)
    print("Deploying Bear Agent to Vertex AI Agent Engine")
    print("=" * 60)
    print(f"Project: {project_id}")
    print(f"Location: {location}")
    print(f"Staging Bucket: {staging_bucket}\n")

    # Create agent card with production transport
    bear_agent_card = create_bear_agent_card()
    bear_agent_card.preferred_transport = TransportProtocol.http_json

    # Wrap agent card and executor in A2A agent
    bear_a2a_agent = A2aAgent(
        agent_card=bear_agent_card,
        agent_executor_builder=BearAgentExecutor,
    )

    print("Step 1: Creating empty Agent Engine...")
    # Create empty Agent Engine first to get the agent_engine_id
    deployed_bear = client.agent_engines.create(
        config={
            "staging_bucket": staging_bucket,
            "display_name": "Bear Risk Analyst",
            "description": bear_agent_card.description,
        }
    )

    # Extract agent_engine_id
    agent_engine_id = deployed_bear.api_resource.name.split("/")[-1]
    print(f"Agent Engine created with ID: {agent_engine_id}")

    print("\nStep 2: Updating Agent Engine with agent and environment variables...")
    # Update Agent Engine with the agent and env vars
    deployed_bear = client.agent_engines.update(
        name=deployed_bear.api_resource.name,
        agent=bear_a2a_agent,
        config={
            "staging_bucket": staging_bucket,
            "requirements": [
                "a2a-sdk",
                "google-cloud-aiplatform[agent_engines,adk]",
                "fastmcp",
                "pydantic",
                "numpy",
            ],
            "extra_packages": ["."],
            "env_vars": {
                "AGENT_ENGINE_ID": agent_engine_id,
            },
        },
    )

    # Construct endpoint
    api_endpoint = f"https://{location}-aiplatform.googleapis.com"
    bear_agent_resource_name = deployed_bear.api_resource.name
    bear_endpoint = f"{api_endpoint}/v1beta1/{bear_agent_resource_name}/a2a/v1/card"

    print(f"\n{'='*60}")
    print("Bear Agent deployed successfully!")
    print(f"{'='*60}")
    print(f"Agent Resource Name: {bear_agent_resource_name}")
    print(f"Agent Engine ID: {agent_engine_id}")
    print(f"A2A Endpoint: {bear_endpoint}")
    print(f"\n✓ VertexAI Session Service: Enabled")
    print(f"✓ VertexAI Memory Bank: Enabled")
    print("\nAdd this to your .env:")
    print(f'BEAR_ENDPOINT="{bear_endpoint}"')
    print("=" * 60)

    return deployed_bear


if __name__ == "__main__":
    deploy_bear_agent()
