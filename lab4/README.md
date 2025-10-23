# Lab 4: Build Multi-Agent Orchestrator

**Duration:** 30 minutes

## Overview

Build a Financial Advisor agent that orchestrates Bear and Bull agents using Agent-to-Agent (A2A) protocol. Learn how to create multi-agent systems where agents communicate to solve complex tasks.

## Prerequisites

- Completed Lab 3: Add MCP Tools
- Understanding of A2A protocol basics
- Local A2A server setup

## Directory Structure

```
lab4/
├── a2a_server.py                    # A2A server infrastructure
├── start_servers.py                 # Launch Bear & Bull servers
├── bear_agent/
│   ├── agent.py
│   ├── agent_card.py                # A2A capability card
│   ├── agent_executor.py            # A2A executor
│   └── agent_mcp/
├── bull_agent/
│   ├── agent.py
│   ├── agent_card.py
│   ├── agent_executor.py
│   └── agent_mcp/
└── financial_advisor_agent/
    ├── agent.py                     # Orchestrator agent
    └── tools.py                     # RemoteA2aAgent tools
```

## What You'll Learn

- Create A2A servers for local testing
- Build RemoteA2aAgent connections
- Use AgentTool to wrap remote agents
- Orchestrate multi-agent workflows
- Test A2A communication locally

## A2A Protocol Overview

A2A (Agent-to-Agent) protocol enables agents to:
- Discover each other's capabilities via agent cards
- Send messages and receive responses
- Maintain conversation context
- Work together on complex tasks

## Step 1: Understand Agent Cards

Agent cards describe capabilities:

```python
from a2a.types import AgentCard

def create_bear_agent_card() -> AgentCard:
    return AgentCard(
        name="bear_risk_analyst",
        description="Risk analyst identifying downside risks",
        skills=["risk_analysis", "divergence_detection"],
    )
```

## Step 2: Start Local A2A Servers

```bash
cd lab4
python start_servers.py
```

This starts:
- Bear Agent: http://127.0.0.1:8001
- Bull Agent: http://127.0.0.1:8002

## Step 3: Explore Financial Advisor

The orchestrator uses `RemoteA2aAgent` to connect:

```python
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.tools.agent_tool import AgentTool

def create_bear_tool() -> AgentTool:
    bear_remote = RemoteA2aAgent(
        name="bear_risk_analyst",
        description="Analyzes risks",
        agent_card="http://localhost:8001",
    )
    return AgentTool(agent=bear_remote)
```

## Step 4: Test Financial Advisor

In a new terminal (keep servers running):

```bash
cd lab4
adk web financial_advisor_agent
```

Try: "Analyze NVDA considering both risks and opportunities"

Watch the Financial Advisor:
1. Calls Bear Agent for risk analysis
2. Calls Bull Agent for opportunities
3. Synthesizes balanced recommendation

## A2A Server Pattern

Creating A2A server:

```python
from a2a.server.apps import A2AStarletteApplication
from google.adk import Runner
from google.adk.a2a.executor import A2aAgentExecutor

# Create ADK Runner
runner = Runner(
    app_name=agent.name,
    agent=agent,
    session_service=InMemorySessionService(),
)

# Create A2A executor
executor = A2aAgentExecutor(runner=runner)

# Create A2A app
app = A2AStarletteApplication(
    agent_card=agent_card,
    http_handler=DefaultRequestHandler(
        agent_executor=executor,
        task_store=InMemoryTaskStore(),
    )
)
```

## Key Concepts

### RemoteA2aAgent
- Proxy for remote agent
- Uses agent card URL for discovery
- Supports same interface as local agents

### AgentTool
- Wraps agents as callable tools
- Enables LLM to call agents
- Handles A2A communication

### Agent Cards
- Describe agent capabilities
- Enable agent discovery
- Define skills and examples

### A2A Communication Flow
1. Financial Advisor receives user query
2. LLM determines which agents to call
3. Sends A2A message to remote agents
4. Remote agents process and respond
5. Orchestrator synthesizes results

## Testing Tips

**Single Agent Test:**
```
"What are the risks in AAPL?"
```
Should only call Bear Agent.

**Both Agents Test:**
```
"Should I invest in MSFT? Give me both perspectives."
```
Should call both Bear and Bull agents.

## What You Accomplished

- Built local A2A servers for testing
- Created RemoteA2aAgent connections
- Built multi-agent orchestrator
- Tested A2A communication locally
- Understood agent-to-agent workflows

## Next Steps

Continue to Lab 5: Deploy to Vertex AI Agent Engine
