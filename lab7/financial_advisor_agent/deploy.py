"""Deploy Financial Advisor Agent to Vertex AI Agent Engine using AdkApp.

Simple is better than complex.
Flat is better than nested.
"""

import os
import logging
from dotenv import load_dotenv
import vertexai
from vertexai import agent_engines

# Configure logging to see deployment progress
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# Load environment variables
load_dotenv()


def deploy_financial_advisor_agent():
    """Deploy Financial Advisor Agent using AdkApp approach.

    This uses the AdkApp template (deploying root agent directly) instead of
    wrapping in A2aAgent. This enables streaming support required by Gemini Enterprise
    while maintaining A2A communication with Bear and Bull agents via RemoteA2aAgent.
    """
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
    location = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
    staging_bucket = os.getenv("BUCKET_URI")
    bear_endpoint = os.getenv("BEAR_ENDPOINT")
    bull_endpoint = os.getenv("BULL_ENDPOINT")

    if not all([project_id, staging_bucket]):
        raise ValueError("Set GOOGLE_CLOUD_PROJECT and BUCKET_URI in .env")

    if not all([bear_endpoint, bull_endpoint]):
        raise ValueError(
            "Set BEAR_ENDPOINT and BULL_ENDPOINT in .env. "
            "Deploy Bear and Bull agents first."
        )

    # Initialize Vertex AI
    vertexai.init(project=project_id, location=location, staging_bucket=staging_bucket)

    print("=" * 60)
    print("Deploying Financial Advisor Agent to Vertex AI Agent Engine")
    print("=" * 60)
    print(f"Project: {project_id}")
    print(f"Location: {location}")
    print(f"Staging Bucket: {staging_bucket}")
    print(f"Bear Endpoint: {bear_endpoint}")
    print(f"Bull Endpoint: {bull_endpoint}")
    print()
    print("Using ModuleAgent with AdkApp for Gemini Enterprise streaming support...")
    print()

    # Deploy using ModuleAgent to avoid serialization issues
    # The agent_app will be imported at runtime on Agent Engine
    deployed_advisor = agent_engines.create(
        agent_engine=agent_engines.ModuleAgent(
            module_name="agent_app",
            agent_name="agent_app",
            register_operations={
                '': ['get_session', 'list_sessions', 'create_session', 'delete_session'],
                'async': [
                    'async_get_session',
                    'async_list_sessions',
                    'async_create_session',
                    'async_delete_session',
                    'async_add_session_to_memory',
                    'async_search_memory'
                ],
                'stream': ['stream_query', 'streaming_agent_run_with_events'],
                'async_stream': ['async_stream_query']
            },
            agent_framework="google-adk",
        ),
        display_name="Financial Advisor",
        description="Balanced financial advisor coordinating risk and opportunity analysis.",
        requirements=[
            "google-cloud-aiplatform[agent_engines,adk]>=1.112.0",
            "a2a-sdk>=0.3.4",
            "httpx",
            "google-auth",
        ],
        extra_packages=["."],
        env_vars={
            "BEAR_ENDPOINT": bear_endpoint,
            "BULL_ENDPOINT": bull_endpoint,
        },
    )

    # Extract deployment info
    advisor_agent_resource_name = deployed_advisor.resource_name
    agent_engine_id = advisor_agent_resource_name.split("/")[-1]
    api_endpoint = f"https://{location}-aiplatform.googleapis.com"
    advisor_endpoint = f"{api_endpoint}/v1beta1/{advisor_agent_resource_name}/a2a/v1/card"

    print(f"\n{'='*60}")
    print("Financial Advisor Agent deployed successfully!")
    print(f"{'='*60}")
    print(f"Agent Resource Name: {advisor_agent_resource_name}")
    print(f"Agent Engine ID: {agent_engine_id}")
    print(f"A2A Endpoint: {advisor_endpoint}")
    print(f"\n✓ VertexAI Session Service: Enabled")
    print(f"✓ VertexAI Memory Bank: Enabled")
    print(f"✓ Coordinating Bear and Bull Agents via A2A")
    print(f"✓ Streaming Support: Enabled (AdkApp approach)")
    print("\nAdd this to your .env:")
    print(f'ADVISOR_ENDPOINT="{advisor_endpoint}"')
    print(f'ADVISOR_RESOURCE_NAME="{advisor_agent_resource_name}"')
    print("=" * 60)

    return deployed_advisor


if __name__ == "__main__":
    deploy_financial_advisor_agent()
