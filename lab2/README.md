# Lab 2: Build Bear and Bull Agents

**Duration:** 45 minutes

## Overview

Build two specialized AI agents using Google's Agent Development Kit (ADK): a Bear Agent for risk analysis and a Bull Agent for opportunity analysis using Gemini models.

## Prerequisites

- Completed Lab 0: Environment Setup
- ADK installed (`adk` command available)
- Python 3.10+

## Directory Structure

```
lab2/
├── bear_agent/
│   ├── __init__.py
│   └── agent.py        # Bear agent with Gemini
└── bull_agent/
    ├── __init__.py
    └── agent.py        # Bull agent with Gemini
```

## What You'll Learn

- Create ADK agents with LlmAgent
- Define agent personalities with system instructions
- Use Gemini models for agent reasoning
- Test agents locally with ADK Web

## Step 1: Explore Bear Agent

The Bear Agent focuses on risk analysis:

```python
from google.adk.agents import LlmAgent

BEAR_SYSTEM_INSTRUCTION = (
    "You are a cautious risk analyst focused on identifying potential "
    "downside catalysts, warning signals, and protective strategies..."
)

root_agent = LlmAgent(
    name="bear_agent",
    model="gemini-2.5-flash",
    description="Cautious analyst focused on risk analysis.",
    instruction=BEAR_SYSTEM_INSTRUCTION,
)
```

## Step 2: Explore Bull Agent

The Bull Agent focuses on opportunities:

```python
from google.adk.agents import LlmAgent

BULL_SYSTEM_INSTRUCTION = (
    "You are an optimistic market analyst focused on identifying "
    "growth opportunities, bullish patterns, and upside catalysts..."
)

root_agent = LlmAgent(
    name="bull_agent",
    model="gemini-2.5-flash",
    description="Optimistic analyst focused on growth opportunities.",
    instruction=BULL_SYSTEM_INSTRUCTION,
)
```

## Step 3: Test Bear Agent

```bash
cd lab2
adk web bear_agent
```

Try: "What are the key risks in tech stocks?"

## Step 4: Test Bull Agent

```bash
adk web bull_agent
```

Try: "What growth opportunities exist in AI sector?"

## Key Concepts

### ADK LlmAgent
- Wraps LLM with agent capabilities
- Supports tools, memory, and state
- Model-agnostic (Gemini, Claude, etc.)

### System Instructions
- Defines agent personality and behavior
- Sets expectations for responses
- Critical for consistent agent behavior

### Root Agent Pattern
- ADK Web looks for `root_agent` export
- Entry point for agent execution
- Must be defined in agent module

## What You Accomplished

- Created two specialized agents with distinct personalities
- Used Gemini models for agent reasoning
- Tested agents locally with ADK Web
- Understood basic ADK agent structure

## Next Steps

Continue to Lab 3: Adding MCP Tools to extend agent capabilities
