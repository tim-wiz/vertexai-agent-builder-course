# Lab 5: Deploy to Vertex AI Agent Engine

**Duration:** 30 minutes

## Overview

Deploy Bear, Bull, and Financial Advisor agents to Vertex AI Agent Engine. Learn production deployment patterns, A2A endpoints, and Vertex AI managed services.

## Prerequisites

- Completed Lab 4: Build Multi-Agent Orchestrator
- GCP project with Vertex AI enabled
- GCS bucket for staging
- `.env` configured with project details

## Directory Structure

```
lab5/
├── bear_agent/
│   ├── agent.py
│   ├── agent_card.py
│   ├── agent_executor.py        # Vertex AI executor
│   ├── deploy.py                # Deployment script
│   └── agent_mcp/
├── bull_agent/
│   ├── agent.py
│   ├── agent_card.py
│   ├── agent_executor.py
│   ├── deploy.py
│   └── agent_mcp/
└── financial_advisor_agent/
    ├── agent.py
    ├── tools.py
    └── auth.py                   # GCP auth helpers
```

## What You'll Learn

- Deploy agents to Vertex AI Agent Engine
- Use VertexAiSessionService for state
- Configure A2A endpoints
- Update orchestrator with production endpoints
- Test deployed agents

## Step 1: Verify Configuration

```bash
cd lab5
cat .env
```

Ensure set:
- `GOOGLE_CLOUD_PROJECT`
- `GOOGLE_CLOUD_LOCATION`
- `BUCKET_URI`

## Step 2: Deploy Bear Agent

```bash
python bear_agent/deploy.py
```

This:
1. Creates agent card
2. Builds agent executor with VertexAI services
3. Wraps in A2aAgent
4. Deploys to Agent Engine
5. Returns A2A endpoint

Copy the `BEAR_ENDPOINT` to `.env`.

## Step 3: Deploy Bull Agent

```bash
python bull_agent/deploy.py
```

Copy the `BULL_ENDPOINT` to `.env`.

## Step 4: Update Financial Advisor

Ensure `.env` has both endpoints:
```
BEAR_ENDPOINT="https://us-central1-aiplatform.googleapis.com/v1beta1/..."
BULL_ENDPOINT="https://us-central1-aiplatform.googleapis.com/v1beta1/..."
```

## Step 5: Test Deployed Agents

Use ADK Web or API to test.

## Agent Executor Pattern

Production executors use Vertex AI services:

```python
from google.adk.sessions import VertexAiSessionService
from google.adk.memory import VertexAiMemoryBankService

class BearAgentExecutor(AgentExecutor):
    def _init_agent(self):
        session_service = VertexAiSessionService(
            project=project_id,
            location=location,
            agent_engine_id=agent_engine_id,
        )
        memory_service = VertexAiMemoryBankService(
            project=project_id,
            location=location,
            agent_engine_id=agent_engine_id,
        )

        self.runner = Runner(
            app_name=self.agent.name,
            agent=self.agent,
            session_service=session_service,
            memory_service=memory_service,
        )
```

## Deployment Flow

1. **Create Empty Agent Engine:**
   ```python
   deployed = client.agent_engines.create(
       config={
           "staging_bucket": staging_bucket,
           "display_name": "Bear Risk Analyst",
       }
   )
   ```

2. **Update with Agent:**
   ```python
   deployed = client.agent_engines.update(
       name=deployed.api_resource.name,
       agent=A2aAgent(agent_card, agent_executor_builder),
       config={
           "requirements": [...],
           "env_vars": {"AGENT_ENGINE_ID": agent_engine_id},
       }
   )
   ```

3. **Extract A2A Endpoint:**
   ```python
   endpoint = f"{api_endpoint}/v1beta1/{resource_name}/a2a/v1/card"
   ```

## Key Concepts

### Vertex AI Agent Engine
- Managed agent hosting
- Auto-scaling infrastructure
- Built-in A2A protocol support

### VertexAiSessionService
- Persistent conversation state
- Multi-turn dialogue support
- Linked to agent_engine_id

### VertexAiMemoryBankService
- Long-term memory storage
- Context retention across sessions
- RAG integration

### A2A Endpoints
- Production agent URLs
- Used by RemoteA2aAgent
- Discoverable via agent cards

## Environment Variables

Executors receive `AGENT_ENGINE_ID` via env vars:

```python
agent_engine_id = os.environ.get("AGENT_ENGINE_ID")

session_service = VertexAiSessionService(
    project=project_id,
    location=location,
    agent_engine_id=agent_engine_id,
)
```

## Troubleshooting

### Deployment Fails
Check:
- GCS bucket exists and is accessible
- Vertex AI API enabled
- Correct project/location in `.env`

### Missing Dependencies
Ensure `requirements` in deployment includes all packages.

### Session Errors
Verify `AGENT_ENGINE_ID` is passed as env var in deployment config.

## What You Accomplished

- Deployed agents to Vertex AI Agent Engine
- Configured Vertex AI session and memory services
- Obtained production A2A endpoints
- Understood deployment patterns
- Prepared for production testing

## Next Steps

Continue to Lab 6: Test Production Deployment
