# Lab 3: Add MCP Tools to Agents

**Duration:** 45 minutes

## Overview

Extend Bear and Bull agents with custom tools using Model Context Protocol (MCP). Learn how to create specialized market analysis tools that agents can use to provide data-driven insights.

## Prerequisites

- Completed Lab 2: Build Bear and Bull Agents
- Understanding of async Python
- FastMCP library

## Directory Structure

```
lab3/
├── bear_agent/
│   ├── agent.py
│   └── agent_mcp/
│       ├── server.py       # MCP server
│       ├── tools.py        # Bear tools
│       └── market_data.py  # Data generator
└── bull_agent/
    ├── agent.py
    └── agent_mcp/
        ├── server.py
        ├── tools.py        # Bull tools
        └── market_data.py
```

## What You'll Learn

- Create MCP tools with FastMCP
- Connect MCP tools to ADK agents
- Test agents with custom tools
- Understand MCPToolset integration

## MCP Tools

### Bear Tools (Risk Analysis)
- `risk_scanner`: Identify downside risks
- `divergence_detector`: Detect bearish divergences
- `exit_signal_monitor`: Monitor exit signals

### Bull Tools (Opportunity)
- `find_breakout_patterns`: Identify breakouts
- `momentum_screener`: Screen momentum stocks
- `entry_signal_detector`: Detect entry points

## Step 1: Explore Tool Pattern

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("bear-agent-tools")

@mcp.tool()
async def risk_scanner(symbol: str) -> str:
    """Scan for downside risks.

    Args:
        symbol: Stock symbol (e.g., NVDA)

    Returns:
        Risk analysis report
    """
    return result
```

## Step 2: Connect Tools to Agent

```python
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset

root_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="bear_agent",
    instruction=BEAR_SYSTEM_INSTRUCTION,
    tools=[
        MCPToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command="python",
                    args=[str(AGENT_DIR / "agent_mcp" / "server.py")],
                ),
            ),
        )
    ],
)
```

## Step 3: Test Bear Agent

```bash
cd lab3
adk web bear_agent
```

Try: "Run a risk scan on NVDA"

## Step 4: Test Bull Agent

```bash
adk web bull_agent
```

Try: "Find breakout patterns for MSFT"

## Key Concepts

### FastMCP
- `@mcp.tool()` decorator defines tools
- Tools must be async functions
- Docstrings become tool descriptions

### MCPToolset
- Spawns MCP server as subprocess
- Communicates via stdio
- Auto-discovers tools

### Tool Discovery
- Agent gets tool descriptions
- LLM decides when to call tools
- Results incorporated in response

## What You Accomplished

- Created custom MCP tools
- Connected tools to agents
- Tested tool-enhanced agents
- Understood MCP integration

## Next Steps

Continue to Lab 4: Build Multi-Agent Orchestrator
