<mark style="background-color: #e1e100">_This is a personal project by Ivan Nardini to explore how to build and deploy a simple multi-agents system with Vertex AI Agent Builder stack._</mark>

<mark style="background-color: #e1e100">_This repository is not a Google product. And it is not officially support._</mark>

# GCP Agent Stack Workshop

**Build and deploy multi-agent systems on Google Cloud with Vertex AI, ADK, MCP, A2A, and Gemini Enterprise**

A hands-on workshop teaching developers how to build, test, and deploy production-ready AI agent systems using Google Cloud Platform's agent development tools.

## What You'll Build

A complete **Trading Analysis Platform** featuring:

- **Bear Agent** (Risk Analysis) - ADK + MCP + Gemini
- **Bull Agent** (Opportunity Analysis) - ADK + MCP + Claude
- **Financial Advisor** - Coordinates agents using A2A protocol
- **Two Deployment Options:**
  - **Option A**: Deploy to Gemini Enterprise (managed, built-in UI)
  - **Option B**: Build custom UI with AG-UI on Cloud Run

## Architecture

### Option A: Gemini Enterprise (Recommended)

```
Gemini Enterprise (Built-in UI)
    |
    v
Financial Advisor (Vertex AI Agent Engine)
    |
    +-- Bear Agent (Vertex AI Agent Engine)
    +-- Bull Agent (Vertex AI Agent Engine)
```

### Option B: Custom UI with AG-UI

```
AG-UI (Cloud Run)
    |
    v
Financial Advisor (Vertex AI Agent Engine)
    |
    +-- Bear Agent (Vertex AI Agent Engine)
    +-- Bull Agent (Vertex AI Agent Engine)
```

## Workshop Labs

| Lab       | Title                          | Duration | Topics                                                   |
| --------- | ------------------------------ | -------- | -------------------------------------------------------- |
| **Lab 0** | Environment Setup              | 15 min   | GCP setup, dependencies, configuration                   |
| **Lab 1** | Gemini CLI Introduction        | 20 min   | AI-assisted coding with Gemini CLI                       |
| **Lab 2** | Build Bear and Bull Agents     | 45 min   | ADK, Gemini, agent personalities                         |
| **Lab 3** | Add MCP Tools                  | 45 min   | FastMCP, custom tools, MCPToolset                        |
| **Lab 4** | Build Multi-Agent Orchestrator | 30 min   | A2A protocol, RemoteA2aAgent, local A2A servers          |
| **Lab 5** | Deploy to Vertex AI            | 30 min   | Agent Engine, Vertex AI services, A2A endpoints          |
| **Lab 6** | Test Production                | 20 min   | Production testing, monitoring, debugging                |
| **Lab 7** | Deploy to Gemini Enterprise    | 20 min   | **Option A** - Enterprise deployment (placeholder)       |
| **Lab 8** | Custom AG-UI on Cloud Run      | 30 min   | **Option B** - Custom UI with A2A protocol (placeholder) |

**Total Time:** 3.5-4 hours (choose either Lab 7 OR Lab 8)

Each lab folder contains a detailed README with step-by-step instructions.

## Quick Start

### Prerequisites

- Google Cloud Platform account
- Python 3.10+
- uv (package manager)
- Basic Python knowledge
- Terminal/command line familiarity

### Setup

1. Clone the repository

   ```bash
   git clone <repository-url>
   cd gcp_agent_stack
   ```

2. Install dependencies

   ```bash
   uv sync
   ```

3. Configure environment

   ```bash
   cp .env.example .env
   # Edit .env with your GCP project details
   ```

4. Start with Lab 1
   ```bash
   cd lab1
   cat README.md
   ```

## Repository Structure

```
vertexai-agent-builder-course/
├── README.md                      # This file
├── pyproject.toml                 # Project dependencies
├── config.py                      # Centralized configuration
├── verify_setup.py                # Setup verification script
├── .env.example                   # Environment template
├── lab1/                          # Gemini CLI intro (placeholder)
│   └── README.md
├── lab2/                          # Build Bear and Bull agents
│   ├── README.md
│   ├── bear_agent/
│   └── bull_agent/
├── lab3/                          # Add MCP tools
│   ├── README.md
│   ├── bear_agent/
│   │   └── agent_mcp/            # Bear MCP tools
│   └── bull_agent/
│       └── agent_mcp/            # Bull MCP tools
├── lab4/                          # Multi-agent orchestrator
│   ├── README.md
│   ├── a2a_server.py             # Local A2A server infrastructure
│   ├── start_servers.py          # Launch servers script
│   ├── bear_agent/
│   ├── bull_agent/
│   └── financial_advisor_agent/  # Orchestrator
├── lab5/                          # Deploy to Vertex AI
│   ├── README.md
│   ├── bear_agent/
│   │   └── deploy.py             # Bear deployment script
│   ├── bull_agent/
│   │   └── deploy.py             # Bull deployment script
│   └── financial_advisor_agent/
├── lab6/                          # Production testing
│   ├── README.md
│   ├── bear_agent/
│   ├── bull_agent/
│   └── financial_advisor_agent/
├── lab7/                          # Gemini Enterprise (placeholder)
│   └── README.md
└── lab8/                          # Custom AG-UI on Cloud Run (placeholder)
    └── README.md
```

## Key Technologies

- **Vertex AI Agent Engine** - Managed agent deployment
- **Google ADK** - Agent Development Kit
- **MCP** - Model Context Protocol for tools
- **A2A Protocol** - Agent-to-Agent communication
- **Gemini** - Google's AI model
- **Claude** - Anthropic's AI model via Vertex AI
- **LiteLLM** - Multi-model routing
- **uv** - Fast Python package manager
- **Gemini Enterprise** - Enterprise agent platform (Option A)
- **AG-UI Protocol** - Agent-User Interaction (Option B)

## Learning Objectives

By completing this workshop, you'll learn to:

- Build AI agents with Google ADK
- Create custom tools using MCP (Model Context Protocol)
- Enable agent communication via A2A protocol
- Deploy agents to Vertex AI Agent Engine
- Integrate multiple AI models (Gemini, Claude)
- Use Gemini CLI for AI-assisted development
- Test multi-agent systems locally with A2A servers
- **Option A**: Deploy to Gemini Enterprise with built-in UI
- **Option B**: Build custom chat UIs with AG-UI on Cloud Run
- Follow Python best practices (Zen of Python)

## License

Apache 2.0 License

## Development Commands

```bash
# Install dependencies
uv sync

# Verify setup
python verify_setup.py

# Format code
uv run black .

# Lint
uv run ruff check .

# Start local A2A servers (Lab 4+)
cd lab4
python start_servers.py

# Deploy agents (Lab 5+)
cd lab5
python bear_agent/deploy.py
python bull_agent/deploy.py
```

## Support

- Check each lab's README for detailed instructions
- Review `config.py` for configuration settings
- Open an issue for bugs or questions

---

Ready to build multi-agent systems? Start with [Lab 1](lab1/README.md)
