# Lab 6: Test Production Deployment

**Duration:** 20 minutes

## Overview

Test deployed agents in production, verify A2A communication, and monitor multi-agent workflows on Vertex AI Agent Engine.

## Prerequisites

- Completed Lab 5: Deploy to Vertex AI
- All three agents deployed
- `.env` configured with endpoints

## Directory Structure

```
lab6/
├── bear_agent/
├── bull_agent/
└── financial_advisor_agent/
```

## What You'll Learn

- Test production A2A endpoints
- Verify agent communication
- Monitor agent execution
- Debug multi-agent workflows
- Validate Vertex AI services

## Step 1: Verify Endpoints

Check `.env` has production endpoints:

```bash
cd lab6
cat .env
```

Should show:
```
BEAR_ENDPOINT="https://..."
BULL_ENDPOINT="https://..."
```

## Step 2: Test Individual Agents

Test Bear Agent:

```bash
# View agent card
curl $BEAR_ENDPOINT
```

Test Bull Agent:

```bash
curl $BULL_ENDPOINT
```

## Step 3: Test Financial Advisor

The orchestrator connects to deployed agents:

```python
# tools.py uses production endpoints
bear_endpoint = os.environ.get("BEAR_ENDPOINT")
bull_endpoint = os.environ.get("BULL_ENDPOINT")

bear_remote = RemoteA2aAgent(
    name="bear_risk_analyst",
    agent_card=bear_endpoint,
)
```

## Step 4: Monitor in GCP Console

1. Open GCP Console
2. Navigate to Vertex AI > Agent Engine
3. View deployed agents
4. Check execution logs
5. Monitor usage metrics

## Testing Scenarios

### Scenario 1: Single Agent Call
**Query:** "What are the risks in NVDA?"
**Expected:** Only Bear Agent called

### Scenario 2: Multi-Agent Orchestration
**Query:** "Analyze MSFT from both risk and opportunity perspectives"
**Expected:** Both agents called, results synthesized

### Scenario 3: Session Persistence
**Query 1:** "Analyze AAPL"
**Query 2:** "What about the risks we discussed?"
**Expected:** Agent remembers previous context

## Key Concepts

### Production A2A Communication
- Agents communicate via HTTPS
- Uses GCP authentication
- Supports distributed deployment

### Session Management
- VertexAiSessionService maintains state
- Sessions persist across requests
- Context preserved in multi-turn dialogue

### Memory Bank
- Long-term memory storage
- Accessible across sessions
- Enables context retention

## Debugging Tips

### Check Agent Logs
In GCP Console, view execution logs for errors.

### Verify Authentication
Ensure service account has permissions:
- Vertex AI User
- Storage Object Viewer

### Test Endpoints Individually
Use `curl` to verify each endpoint responds.

### Check Environment Variables
Ensure `.env` loaded correctly:

```python
import os
from dotenv import load_dotenv

load_dotenv()
print(os.getenv("BEAR_ENDPOINT"))
```

## Monitoring Metrics

Track:
- Request latency
- Success/error rates
- Token usage
- Agent call frequency

## What You Accomplished

- Tested production A2A endpoints
- Verified multi-agent communication
- Monitored agent execution
- Validated Vertex AI services
- Prepared for production use

## Next Steps

Choose your deployment option:
- Lab 7: Deploy to Gemini Enterprise (managed UI)
- Lab 8: Build custom UI with AG-UI (optional)
