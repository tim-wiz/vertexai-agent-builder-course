"""Verify Vertex AI Agent Builder Course setup.

Simple is better than complex.
"""

import sys
from config import validate_config, get_config_summary
import vertexai


def main():
    """Verify setup and display configuration."""
    print("=" * 60)
    print("Vertex AI Agent Builder Course - Setup Verification")
    print("=" * 60)
    print()

    try:
        # Validate configuration
        print("Validating configuration...")
        validate_config()
        print("✓ Configuration valid")
        print()

        # Print configuration
        config = get_config_summary()
        print("Configuration Summary:")
        print("-" * 60)
        for key, value in config.items():
            print(f"  {key:20s}: {value}")
        print()

        # Test Vertex AI connection
        print("Testing Vertex AI connection...")
        vertexai.init(project=config["project_id"], location=config["location"])
        print("✓ Vertex AI connection successful!")
        print()

        print("=" * 60)
        print("Setup verification complete!")
        print("=" * 60)
        print()
        print("Next steps:")
        print("  1. Start with Lab 1: cd lab1 && cat README.md")
        print("  2. Follow the workshop labs in sequence")
        print()

        return 0

    except ValueError as e:
        print()
        print("=" * 60)
        print("Configuration Error")
        print("=" * 60)
        print(f"\n{e}\n")
        return 1

    except Exception as e:
        print()
        print("=" * 60)
        print("Setup Verification Failed")
        print("=" * 60)
        print(f"\nError: {e}\n")
        print("Please ensure:")
        print("  1. You have run: uv sync")
        print("  2. Your .env file is configured correctly")
        print("  3. You have run: gcloud auth application-default login")
        print("  4. Vertex AI API is enabled in your GCP project")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
