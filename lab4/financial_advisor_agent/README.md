# Financial Advisor Agent

Orchestrator agent that coordinates Bear and Bull agents for balanced market analysis.

## Architecture

- **Framework:** Google ADK
- **Model:** Gemini 2.5 Flash
- **Pattern:** Multi-agent coordination via A2A protocol
- **Deployment:** ADK Web (local testing) or Agent Engine (production)

## Structure

```
financial_advisor_agent/
├── __init__.py          # Package exports
├── agent.py             # root_agent for ADK Web
├── tools.py             # Remote agents + AgentTool wrappers
└── README.md            # This file
```

## How It Works

The Financial Advisor uses A2A protocol to coordinate two specialized agents:

1. **Bear Agent** - Risk analysis and warning signals
2. **Bull Agent** - Opportunity analysis and bullish patterns

It synthesizes both perspectives to provide balanced recommendations.

## Usage with ADK Web

### Prerequisites

Start local A2A servers:

```bash
# From project root
uv run python -m deploy.local.start_servers
```

### Set Environment Variables

```bash
export BEAR_ENDPOINT="http://localhost:8001"
export BULL_ENDPOINT="http://localhost:8002"
```

### Test with ADK Web

Point ADK Web to `deploy/local/financial_advisor_agent/agent.py`

The `root_agent` will automatically coordinate with Bear and Bull agents.

## Dependencies

Defined in project `pyproject.toml`:
- google-cloud-aiplatform[adk]
- a2a-sdk

## Production Deployment

See `deploy/agent_engine/deploy_orchestrator.py` for Vertex AI deployment.
