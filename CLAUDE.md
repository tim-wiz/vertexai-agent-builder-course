# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Educational workshop for building multi-agent trading analysis systems using Google Cloud Platform's agent development tools. Implements a three-agent architecture: Bear Agent (risk analysis), Bull Agent (opportunity analysis), and Financial Advisor (orchestrator).

## Development Commands

### Environment Setup
```bash
# Install dependencies
uv sync

# Configure environment
cp .env.example .env
# Edit .env with your GCP project details

# Verify setup
python verify_setup.py
```

### Testing Local A2A Communication
```bash
# Start both Bear and Bull agents as A2A servers
cd deploy/local
python start_servers.py
# Bear Agent: http://127.0.0.1:8001
# Bull Agent: http://127.0.0.1:8002

# Test Financial Advisor (in separate terminal)
python -c "from financial_advisor_agent.agent import root_agent; ..."
```

### Deploy to Vertex AI Agent Engine
```bash
# Deploy individual agents
cd deploy/agent_engine
python bear_agent/deploy.py    # Deploys Bear Agent
python bull_agent/deploy.py    # Deploys Bull Agent

# After deployment, update .env with BEAR_ENDPOINT and BULL_ENDPOINT
# Then deploy orchestrator
python financial_advisor_agent/deploy.py
```

### Code Quality
```bash
# Format code
uv run black .

# Lint
uv run ruff check .
```

## Architecture

### Three-Agent System
1. **Bear Agent** (`services/bear_agent/`)
   - ADK LlmAgent with Gemini 2.5 Flash
   - MCP tools: risk_scanner, divergence_detector, exit_signal_monitor
   - Focuses on risk analysis and warning signals

2. **Bull Agent** (`services/bull_agent/`)
   - ADK LlmAgent with Gemini 2.5 Flash
   - MCP tools: find_breakout_patterns, momentum_screener, entry_signal_detector
   - Focuses on opportunities and growth potential

3. **Financial Advisor** (`deploy/local/financial_advisor_agent/`)
   - ADK LlmAgent coordinating Bear and Bull agents
   - Uses RemoteA2aAgent via AgentTool for agent-to-agent communication
   - Synthesizes balanced recommendations

### Agent Communication (A2A Protocol)
- **Local Testing**: `deploy/local/a2a_server.py` creates A2A servers using A2AStarletteApplication
- **Production**: Agents deployed to Vertex AI Agent Engine communicate via A2A endpoints
- Financial Advisor uses `RemoteA2aAgent` to call Bear/Bull agents as tools

### MCP (Model Context Protocol)
- Tools defined using FastMCP (`@mcp.tool()` decorator)
- Each agent has dedicated MCP tools in `services/{agent}/mcp/tools.py`
- Tools imported and passed to LlmAgent during creation

### Deployment Options
- **Option A**: Gemini Enterprise (managed UI, Lab 7)
- **Option B**: Custom AG-UI on Cloud Run (Lab 8)

## Key Directories

- `services/`: Agent implementations for local development
- `deploy/local/`: Local A2A testing infrastructure with servers
- `deploy/agent_engine/`: Vertex AI deployment scripts with agent executors
- `utils/`: Shared utilities (market_data.py, auth.py)
- `labs/`: 9 workshop labs (lab0-lab8)
- `config.py`: Centralized configuration from .env

## Configuration

Environment variables in `.env`:
- `GOOGLE_CLOUD_PROJECT`: GCP project ID
- `GOOGLE_CLOUD_LOCATION`: Deployment region (us-central1)
- `BUCKET_URI`: GCS bucket for staging (gs://your-bucket)
- `BEAR_ENDPOINT`: Bear Agent A2A endpoint (after deployment)
- `BULL_ENDPOINT`: Bull Agent A2A endpoint (after deployment)

Configuration accessed via `config.py` module.

## ADK Agent Pattern

All agents follow this structure:
```python
from google.adk.agents import LlmAgent

agent = LlmAgent(
    name="agent_name",
    model="gemini-2.5-flash",
    description="Agent purpose",
    instruction="System instruction defining personality",
    tools=[tool1, tool2, tool3]  # MCP tools or AgentTools
)
```

## MCP Tool Pattern

Tools defined with FastMCP:
```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("tool-server-name")

@mcp.tool()
async def tool_name(param: str) -> str:
    """Tool description for agent."""
    # Tool implementation
    return result
```

## A2A Server Pattern

Create A2A server for local testing:
1. Create Runner with agent and InMemorySessionService
2. Create A2aAgentExecutor with runner
3. Create DefaultRequestHandler with executor and InMemoryTaskStore
4. Create A2AStarletteApplication with agent_card and handler
5. Serve with uvicorn

## Deployment Pattern

Vertex AI deployment uses:
1. Create agent card with `create_{agent}_agent_card()`
2. Build agent executor class extending BaseAgentExecutor
3. Wrap in `A2aAgent(agent_card, agent_executor_builder)`
4. Deploy with `agent_engines.create()` specifying requirements
5. Extract A2A endpoint from deployed resource

## Code Style

- Follow Zen of Python (explicit > implicit, simple > complex, flat > nested)
- All agent files include relevant Python aphorisms as docstring
- Type hints for function parameters
- Async functions for MCP tools and A2A operations
- Descriptive variable names following snake_case
