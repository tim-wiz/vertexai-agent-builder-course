"""Bull Agent MCP Server - Opportunity-focused market analysis tools.

Readability counts.
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from tools import mcp

if __name__ == "__main__":
    mcp.run(transport="stdio")
