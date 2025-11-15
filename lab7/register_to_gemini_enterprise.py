"""Register Financial Advisor Agent to Gemini Enterprise using Python.

Simple is better than complex.
Explicit is better than implicit.
"""

import os
import json
from dotenv import load_dotenv
from google.auth import default
from google.auth.transport.requests import Request
import requests

# Load environment variables
load_dotenv()


def get_access_token():
    """Get Google Cloud access token for API authentication.

    Returns:
        str: Access token for API requests
    """
    credentials, _ = default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    credentials.refresh(Request())
    return credentials.token


def create_gemini_enterprise_app(
    project_id: str,
    app_id: str,
    display_name: str,
    data_store_ids: list = None,
):
    """Create a Gemini Enterprise application.

    Args:
        project_id: GCP project ID
        app_id: Desired application ID (engine ID)
        display_name: Display name for the application
        data_store_ids: List of data store entity IDs (optional)

    Returns:
        dict: Response from Discovery Engine API
    """
    # Get location from environment and map to Discovery Engine location
    raw_location = os.getenv("GOOGLE_CLOUD_LOCATION", "global")

    # Map region to Discovery Engine location and base URL
    if raw_location.startswith("us-"):
        location = "us"
        base_url = "https://us-discoveryengine.googleapis.com"
    elif raw_location.startswith("eu-"):
        location = "eu"
        base_url = "https://eu-discoveryengine.googleapis.com"
    else:
        location = "global"
        base_url = "https://discoveryengine.googleapis.com"

    # Construct API endpoint
    api_endpoint = (
        f"{base_url}/v1/projects/{project_id}/"
        f"locations/{location}/collections/default_collection/engines?engineId={app_id}"
    )

    # Prepare request payload
    payload = {
        "displayName": display_name,
        "solutionType": "SOLUTION_TYPE_SEARCH",
        "industryVertical": "GENERIC",
        "appType": "APP_TYPE_INTRANET"
    }

    # Add data stores if provided
    if data_store_ids:
        payload["dataStoreEntityIds"] = data_store_ids

    # Get access token
    access_token = get_access_token()

    # Prepare headers
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "X-Goog-User-Project": project_id,
    }

    # Make POST request
    print(f"Creating Gemini Enterprise application...")
    print(f"App ID: {app_id}")
    print(f"Display Name: {display_name}")

    response = requests.post(api_endpoint, headers=headers, json=payload)

    if response.status_code == 200:
        result = response.json()
        print("✓ Gemini Enterprise application created successfully!")

        # Extract engine name from response
        if "response" in result and "name" in result["response"]:
            engine_name = result["response"]["name"]
            # Extract app_id from: projects/.../engines/my-app
            extracted_app_id = engine_name.split("/engines/")[-1]
            print(f"\nExtracted APP_ID: {extracted_app_id}")
            print(f'\nAdd this to your .env file:')
            print(f'GEMINI_ENTERPRISE_APP_ID="{extracted_app_id}"')

        return result
    else:
        print(f"✗ Creation failed with status code: {response.status_code}")
        print(f"Response: {response.text}")
        response.raise_for_status()


def register_agent_to_gemini_enterprise(
    project_number: str,
    app_id: str,
    reasoning_engine_resource_name: str,
    display_name: str,
    description: str,
    tool_description: str,
):
    """Register an Agent Engine to Gemini Enterprise.

    Args:
        project_number: GCP project number
        app_id: Gemini Enterprise application ID
        reasoning_engine_resource_name: Full resource name of deployed Agent Engine
        display_name: Display name for the agent in Gemini Enterprise
        description: Description of the agent
        tool_description: Tool description for when to use this agent

    Returns:
        dict: Response from Discovery Engine API
    """
    # Get location from environment and map to Discovery Engine location
    raw_location = os.getenv("GOOGLE_CLOUD_LOCATION", "global")

    # Map region to Discovery Engine location and base URL
    if raw_location.startswith("us-"):
        location = "us"
        base_url = "https://us-discoveryengine.googleapis.com"
    elif raw_location.startswith("eu-"):
        location = "eu"
        base_url = "https://eu-discoveryengine.googleapis.com"
    else:
        location = "global"
        base_url = "https://discoveryengine.googleapis.com"

    # Construct API endpoint
    api_endpoint = (
        f"{base_url}/v1alpha/projects/{project_number}/"
        f"locations/{location}/collections/default_collection/engines/{app_id}/"
        f"assistants/default_assistant/agents"
    )

    # Prepare request payload
    payload = {
        "displayName": display_name,
        "description": description,
        "adk_agent_definition": {
            "tool_settings": {
                "tool_description": tool_description
            },
            "provisioned_reasoning_engine": {
                "reasoning_engine": reasoning_engine_resource_name
            }
        }
    }

    # Get access token
    access_token = get_access_token()

    # Prepare headers
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "X-Goog-User-Project": project_number,
    }

    # Make POST request
    print(f"Registering agent to Gemini Enterprise...")
    print(f"API Endpoint: {api_endpoint}")
    print(f"Display Name: {display_name}")

    response = requests.post(api_endpoint, headers=headers, json=payload)

    if response.status_code == 200:
        print("✓ Agent registered successfully!")
        return response.json()
    else:
        print(f"✗ Registration failed with status code: {response.status_code}")
        print(f"Response: {response.text}")
        response.raise_for_status()


def list_agents_in_gemini_enterprise(project_number: str, app_id: str):
    """List all agents registered in Gemini Enterprise.

    Args:
        project_number: GCP project number
        app_id: Gemini Enterprise application ID

    Returns:
        dict: List of agents
    """
    # Get location from environment and map to Discovery Engine location
    raw_location = os.getenv("GOOGLE_CLOUD_LOCATION", "global")

    # Map region to Discovery Engine location and base URL
    if raw_location.startswith("us-"):
        location = "us"
        base_url = "https://us-discoveryengine.googleapis.com"
    elif raw_location.startswith("eu-"):
        location = "eu"
        base_url = "https://eu-discoveryengine.googleapis.com"
    else:
        location = "global"
        base_url = "https://discoveryengine.googleapis.com"

    api_endpoint = (
        f"{base_url}/v1alpha/projects/{project_number}/"
        f"locations/{location}/collections/default_collection/engines/{app_id}/"
        f"assistants/default_assistant/agents"
    )

    access_token = get_access_token()
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "X-Goog-User-Project": project_number,
    }

    response = requests.get(api_endpoint, headers=headers)

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Failed to list agents: {response.status_code}")
        print(f"Response: {response.text}")
        response.raise_for_status()


def delete_agent_from_gemini_enterprise(project_number: str, agent_resource_name: str):
    """Delete an agent from Gemini Enterprise.

    Args:
        project_number: GCP project number
        agent_resource_name: Full resource name of the agent to delete

    Returns:
        dict: Response from API
    """
    api_endpoint = f"https://discoveryengine.googleapis.com/v1alpha/{agent_resource_name}"

    access_token = get_access_token()
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "X-Goog-User-Project": project_number,
    }

    response = requests.delete(api_endpoint, headers=headers)

    if response.status_code == 200:
        print("✓ Agent deleted successfully!")
        return response.json()
    else:
        print(f"✗ Deletion failed: {response.status_code}")
        print(f"Response: {response.text}")
        response.raise_for_status()


def main():
    """Main function to register Financial Advisor to Gemini Enterprise."""

    # Load configuration from environment
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
    project_number = os.getenv("PROJECT_NUMBER")
    app_id = os.getenv("GEMINI_ENTERPRISE_APP_ID")
    advisor_resource_name = os.getenv("ADVISOR_RESOURCE_NAME")

    if not all([project_id, project_number, app_id, advisor_resource_name]):
        raise ValueError(
            "Missing required environment variables:\n"
            "- GOOGLE_CLOUD_PROJECT: Your GCP project ID\n"
            "- PROJECT_NUMBER: Your GCP project number\n"
            "- GEMINI_ENTERPRISE_APP_ID: Gemini Enterprise app ID\n"
            "- ADVISOR_RESOURCE_NAME: Financial Advisor Agent Engine resource name\n"
            "\nAdd these to your .env file."
        )

    # Create the Gemini Enterprise application
    print("=" * 60)
    print("Creating Gemini Enterprise application...")
    print("=" * 60)

    create_gemini_enterprise_app(
        project_id=project_id,
        app_id=app_id,
        display_name="Financial Advisor Gemini Enterprise",
    )
    print()

    # Agent configuration
    display_name = "Financial Market Advisor"
    description = (
        "Multi-agent financial advisor coordinating Bear and Bull analysts "
        "for balanced market insights"
    )
    tool_description = (
        "**ALWAYS USE THIS TOOL for financial and market analysis questions.** "
        "Expert financial advisor that provides balanced market analysis by coordinating "
        "specialized Bear (risk) and Bull (opportunity) analysts. "
        "Use for: market analysis, stock recommendations, risk assessment, "
        "technical patterns, entry/exit signals, and comprehensive trading insights."
    )

    print("=" * 60)
    print("Registering Financial Advisor to Gemini Enterprise")
    print("=" * 60)
    print(f"Project Number: {project_number}")
    print(f"App ID: {app_id}")
    print(f"Agent Engine Resource: {advisor_resource_name}")
    print()

    # Register the agent
    try:
        result = register_agent_to_gemini_enterprise(
            project_number=project_number,
            app_id=app_id,
            reasoning_engine_resource_name=advisor_resource_name,
            display_name=display_name,
            description=description,
            tool_description=tool_description,
        )

        print("\n" + "=" * 60)
        print("Registration Response:")
        print("=" * 60)
        print(json.dumps(result, indent=2))

        # List all agents to verify
        print("\n" + "=" * 60)
        print("Listing all agents in Gemini Enterprise:")
        print("=" * 60)
        agents = list_agents_in_gemini_enterprise(project_number, app_id)
        print(json.dumps(agents, indent=2))

        print("\n" + "=" * 60)
        print("Next Steps:")
        print("=" * 60)
        print("1. Go to Google Cloud Console")
        print("2. Navigate to Discovery Engine → Gemini Enterprise")
        print("3. Select your Gemini Enterprise application")
        print("4. Click 'Agents' tab")
        print("5. Find 'Financial Market Advisor' under 'From your organization'")
        print("6. Start a conversation to test!")
        print("\nExample questions:")
        print("- Analyze AAPL stock")
        print("- What are the risks and opportunities for TSLA?")
        print("- Should I buy or sell NVDA based on current patterns?")
        print("=" * 60)

    except Exception as e:
        print(f"\n✗ Error during registration: {e}")
        raise


if __name__ == "__main__":
    main()
