"""Start local A2A servers for Bear and Bull agents.

Simple is better than complex.
"""

import threading
import time
from a2a_server import run_servers_in_background


def main():
    """Start Bear and Bull agents as local A2A servers."""
    print("=" * 60)
    print("Starting Local A2A Servers")
    print("=" * 60)
    print()

    # Start the A2A servers in background thread
    server_thread = threading.Thread(target=run_servers_in_background, daemon=True)
    server_thread.start()

    # Wait for servers to be ready
    time.sleep(3)

    print()
    print("=" * 60)
    print("Servers are running!")
    print("=" * 60)
    print()
    print("Now you can:")
    print("1. Test with ADK Web")
    print("2. Access agent cards:")
    print("   - Bear: http://localhost:8001/.well-known/agent")
    print("   - Bull: http://localhost:8002/.well-known/agent")
    print()
    print("Press Ctrl+C to stop servers")
    print("=" * 60)

    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down servers...")


if __name__ == "__main__":
    main()
