"""Configuration management for Vertex AI Agent Builder Course.

Simple, flat configuration following the Zen of Python.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Google Cloud Configuration
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT", "your-project-id")
LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
REGION = os.getenv("GOOGLE_CLOUD_REGION", "us-central1")

# Cloud Storage
BUCKET_NAME = os.getenv("BUCKET_NAME", f"{PROJECT_ID}-agent-workshop")
BUCKET_URI = os.getenv("BUCKET_URI", f"gs://{BUCKET_NAME}")

# Vertex AI
USE_VERTEXAI = os.getenv("GOOGLE_GENAI_USE_VERTEXAI", "TRUE") == "TRUE"

# Agent A2A Endpoints (set after deployment in Lab 5)
BEAR_ENDPOINT = os.getenv("BEAR_ENDPOINT", "")
BULL_ENDPOINT = os.getenv("BULL_ENDPOINT", "")

# Project paths
ROOT_DIR = Path(__file__).parent
LAB1_DIR = ROOT_DIR / "lab1"
LAB2_DIR = ROOT_DIR / "lab2"
LAB3_DIR = ROOT_DIR / "lab3"
LAB4_DIR = ROOT_DIR / "lab4"
LAB5_DIR = ROOT_DIR / "lab5"
LAB6_DIR = ROOT_DIR / "lab6"
LAB7_DIR = ROOT_DIR / "lab7"


def validate_config():
    """Validate required configuration.

    Returns:
        bool: True if configuration is valid

    Raises:
        ValueError: If required configuration is missing
    """
    if PROJECT_ID == "your-project-id":
        raise ValueError(
            "GOOGLE_CLOUD_PROJECT not set. Please create a .env file with your GCP project ID.\n"
            "Copy .env.example to .env and update with your project details."
        )
    return True


def validate_deployment_config():
    """Validate deployment configuration (for Lab 5+).

    Returns:
        bool: True if deployment configuration is valid

    Raises:
        ValueError: If required deployment configuration is missing
    """
    validate_config()

    if not BUCKET_URI or BUCKET_URI == f"gs://{PROJECT_ID}-agent-workshop":
        raise ValueError(
            "BUCKET_URI not set. Please set BUCKET_URI in your .env file.\n"
            "Example: BUCKET_URI=gs://your-bucket-name"
        )
    return True


def validate_orchestrator_config():
    """Validate orchestrator configuration (for Lab 6+).

    Returns:
        bool: True if orchestrator configuration is valid

    Raises:
        ValueError: If agent endpoints are not configured
    """
    validate_deployment_config()

    if not BEAR_ENDPOINT:
        raise ValueError(
            "BEAR_ENDPOINT not set. Deploy Bear Agent (Lab 5) and add endpoint to .env"
        )

    if not BULL_ENDPOINT:
        raise ValueError(
            "BULL_ENDPOINT not set. Deploy Bull Agent (Lab 5) and add endpoint to .env"
        )

    return True


def get_config_summary():
    """Get a summary of current configuration.

    Returns:
        dict: Configuration summary with all settings
    """
    return {
        "project_id": PROJECT_ID,
        "location": LOCATION,
        "region": REGION,
        "bucket_uri": BUCKET_URI,
        "use_vertexai": USE_VERTEXAI,
        "bear_endpoint": BEAR_ENDPOINT if BEAR_ENDPOINT else "Not configured",
        "bull_endpoint": BULL_ENDPOINT if BULL_ENDPOINT else "Not configured",
    }
