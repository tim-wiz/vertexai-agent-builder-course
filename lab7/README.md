# Lab 7: Deploy Multi-Agent System to Gemini Enterprise

This lab demonstrates deploying the Financial Advisor multi-agent system to Google Cloud Gemini Enterprise (formerly AgentSpace), making it accessible through a managed UI.

**Note**: This lab is **independent** and contains all necessary code to deploy the three-agent system (Bear, Bull, and Financial Advisor) to Gemini Enterprise.

## Architecture

```
Gemini Enterprise (Managed UI)
    ↓
Financial Advisor Agent (Agent Engine)
    ↓ (A2A Protocol)
    ├─→ Bear Agent (Agent Engine) → Risk Analysis Tools
    └─→ Bull Agent (Agent Engine) → Opportunity Analysis Tools
```

## Prerequisites

### 1. Enable Required APIs

Enable the required Google Cloud APIs:

```bash
gcloud services enable discoveryengine.googleapis.com --project=YOUR_PROJECT_ID
gcloud services enable aiplatform.googleapis.com --project=YOUR_PROJECT_ID
```

### 2. Grant IAM Permissions to Discovery Engine Service Account

**Critical**: The Discovery Engine service account needs permission to call your Vertex AI agents. Without this, you'll get "Reasoning Engine Execution failed" errors.

**Steps:**

1. Go to **IAM & Admin > IAM** in Google Cloud Console
2. Check the box **"Include Google-provided role grants"**
3. Search for the Discovery Engine service account:
   - Format: `service-PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com`
   - Replace PROJECT_NUMBER with your actual project number (find in Cloud Console dashboard)
4. Click **"Edit"** (pencil icon) on the service account
5. Click **"ADD ANOTHER ROLE"** and add these roles:
   - **Vertex AI User**
   - **Vertex AI Viewer**
6. Click **"Save"**

**Why this is needed**: When Gemini Enterprise invokes your agent, it runs as the Discovery Engine service account. Without these permissions, it cannot call your Agent Engine deployments, resulting in 404 errors on the `/api/stream_reasoning_engine` endpoint.

**To verify the service account exists:**
```bash
gcloud projects get-iam-policy PROJECT_NUMBER \
  --flatten="bindings[].members" \
  --filter="bindings.members:service-PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com"
```

### 3. Project Allowlisting (If Required)

Some organizations may require project allowlisting for Gemini Enterprise:
- If you encounter persistent authorization errors after completing IAM setup
- Check with your GCP administrator about Gemini Enterprise access
- For Google internal projects, file a request at go/agentspace-bug

### 4. Configure Environment Variables

Update your `.env` file with:

```bash
# GCP Configuration
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_CLOUD_REGION=us-central1
BUCKET_URI=gs://your-bucket

# GCP Project Number (find in Cloud Console dashboard)
PROJECT_NUMBER=123456789

# Gemini Enterprise Configuration
GEMINI_ENTERPRISE_APP_ID=financial-advisor-agent

# Agent Endpoints (will be populated during deployment)
BEAR_ENDPOINT=
BULL_ENDPOINT=
ADVISOR_ENDPOINT=
ADVISOR_RESOURCE_NAME=
```

### 5. Regional Considerations

Gemini Enterprise uses regional Discovery Engine endpoints:
- **US regions** (us-central1, us-east1, etc.) → uses `us-discoveryengine.googleapis.com` with location `us`
- **EU regions** (eu-west1, etc.) → uses `eu-discoveryengine.googleapis.com` with location `eu`
- **Other regions** → uses `discoveryengine.googleapis.com` with location `global`

The `register_to_gemini_enterprise.py` script automatically maps your `GOOGLE_CLOUD_LOCATION` to the correct Discovery Engine endpoint.

## Step 1: Deploy Bear and Bull Agents

Deploy the Bear and Bull agents to Vertex AI Agent Engine:

```bash
cd lab7

# Deploy Bear Agent
python bear_agent/deploy.py

# Deploy Bull Agent
python bull_agent/deploy.py
```

Each deployment will output an A2A endpoint. **Add these to your `.env` file**:
- Copy the Bear Agent endpoint to `BEAR_ENDPOINT`
- Copy the Bull Agent endpoint to `BULL_ENDPOINT`

## Step 2: Deploy Financial Advisor to Agent Engine

Deploy the Financial Advisor agent that coordinates Bear and Bull agents:

```bash
cd lab7/financial_advisor_agent
python deploy.py
```

This will:
1. Deploy the Financial Advisor agent using **AdkApp approach** (enables streaming)
2. Configure it with Bear and Bull endpoints via environment variables
3. Enable VertexAI Session and Memory services
4. Output the `ADVISOR_RESOURCE_NAME` - **add this to your `.env`**

**Note**: This deployment uses the AdkApp template (deploying `root_agent` directly) instead of wrapping in `A2aAgent`. This enables streaming support required by Gemini Enterprise's `streaming_agent_run_with_events` method, while maintaining A2A communication with Bear and Bull agents via `RemoteA2aAgent`.

Expected output:
```
============================================================
Financial Advisor Agent deployed successfully!
============================================================
Agent Resource Name: projects/.../reasoningEngines/...
Agent Engine ID: 1234567890
A2A Endpoint: https://...
✓ VertexAI Session Service: Enabled
✓ VertexAI Memory Bank: Enabled
✓ Coordinating Bear and Bull Agents via A2A
✓ Streaming Support: Enabled (AdkApp approach)

Add this to your .env:
ADVISOR_ENDPOINT="https://..."
ADVISOR_RESOURCE_NAME="projects/.../reasoningEngines/..."
============================================================
```

## Step 3: Register Financial Advisor to Gemini Enterprise

This step creates the Gemini Enterprise application and registers your agent:

```bash
cd lab7
python register_to_gemini_enterprise.py
```

This script will:
1. Create a Gemini Enterprise application (if it doesn't exist)
2. Register the Financial Advisor agent to the application
3. Configure the agent description and capabilities
4. Verify registration by listing all agents

Expected output:
```
============================================================
Creating Gemini Enterprise application...
============================================================
Creating Gemini Enterprise application...
App ID: financial-advisor-agent
Display Name: Financial Advisor Gemini Enterprise
✓ Gemini Enterprise application created successfully!

============================================================
Registering Financial Advisor to Gemini Enterprise
============================================================
Project Number: 7535411036
App ID: financial-advisor-agent
Agent Engine Resource: projects/.../reasoningEngines/...

Registering agent to Gemini Enterprise...
✓ Agent registered successfully!

Next Steps:
1. Go to Google Cloud Console
2. Navigate to Discovery Engine → Gemini Enterprise
3. Select your Gemini Enterprise application
4. Click 'Agents' tab
5. Find 'Financial Market Advisor' under 'From your organization'
6. Start a conversation to test!
============================================================
```

## Step 4: Test in Gemini Enterprise UI

1. Go to **Cloud Console** → **Discovery Engine** → **Gemini Enterprise**
2. Select your Gemini Enterprise application
3. Click **"Go to Gemini Enterprise"** button to open the conversational UI
4. In the agent selector, find **Financial Market Advisor** under "From your organization"
5. Start chatting!

### Example Questions

Try these questions to test the multi-agent system:

**Basic Analysis:**
- "Analyze AAPL stock"
- "What are the current market conditions?"

**Risk-Focused:**
- "What are the risks for TSLA right now?"
- "Are there any warning signals for NVDA?"

**Opportunity-Focused:**
- "What growth opportunities do you see for GOOGL?"
- "Are there any bullish patterns forming?"

**Balanced Analysis:**
- "Should I buy or sell MSFT based on current patterns?"
- "Give me a comprehensive analysis of AMZN"
- "What are both the risks and opportunities for META?"

## Architecture Details

### Agent Communication Flow

1. **User** → Gemini Enterprise UI
2. **Gemini Enterprise** → Financial Advisor Agent (via Agent Engine A2A endpoint)
3. **Financial Advisor** → Bear Agent (via A2A)
4. **Financial Advisor** → Bull Agent (via A2A)
5. **Bear/Bull Agents** → MCP Tools (risk/opportunity analysis)
6. **Financial Advisor** → Synthesizes responses
7. **Gemini Enterprise** → Displays balanced analysis to user

### Key Components

**Financial Advisor Agent (`financial_advisor_agent/`)**:
- `agent.py`: LlmAgent with Bear and Bull tools (via RemoteA2aAgent)
- `tools.py`: RemoteA2aAgent connections to Bear/Bull
- `auth.py`: Authenticated HTTP client for A2A calls
- `deploy.py`: Deployment script using **AdkApp approach**

**Deployment Approach**:
- Uses `agent_engines.create(agent_engine=root_agent)` directly (AdkApp template)
- Does NOT wrap in `A2aAgent` (which doesn't support streaming)
- Enables streaming support required by Gemini Enterprise
- Maintains A2A communication via `RemoteA2aAgent` for Bear/Bull coordination

**Gemini Enterprise Registration (`register_to_gemini_enterprise.py`)**:
- Python-based registration using `requests` library
- Creates Gemini Enterprise application with regional endpoint support
- Configures agent display name and description
- Sets tool description for when Gemini Enterprise should invoke agent
- Validates registration by listing agents

## Environment Variables Reference

```bash
# GCP Configuration
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_LOCATION=us-central1
GOOGLE_CLOUD_REGION=us-central1
BUCKET_URI=gs://your-bucket

# Agent Endpoints (from deployments)
BEAR_ENDPOINT=https://us-central1-aiplatform.googleapis.com/v1beta1/projects/.../a2a/v1/card
BULL_ENDPOINT=https://us-central1-aiplatform.googleapis.com/v1beta1/projects/.../a2a/v1/card
ADVISOR_ENDPOINT=https://us-central1-aiplatform.googleapis.com/v1beta1/projects/.../a2a/v1/card

# Gemini Enterprise Configuration
PROJECT_NUMBER=123456789
GEMINI_ENTERPRISE_APP_ID=financial-advisor-agent
ADVISOR_RESOURCE_NAME=projects/.../locations/.../reasoningEngines/...
```

## Troubleshooting

### Error: "Reasoning Engine Execution failed" with 404 on `/api/stream_reasoning_engine`

**Root Cause**: Gemini Enterprise requires streaming support via `streaming_agent_run_with_events` method. The `A2aAgent` wrapper doesn't support streaming (explicitly raises `ValueError` if streaming enabled).

**Solution**: Lab 7 now uses the **AdkApp deployment approach** (as of this update) which enables streaming support.

If you deployed before this fix:
1. Delete the old agent deployment
2. Redeploy using the updated `deploy.py` (which uses `agent_engines.create(agent_engine=root_agent)`)
3. The new deployment enables streaming while maintaining A2A communication

**Additional troubleshooting** (if streaming deployment still fails):

1. Verify Discovery Engine API is enabled:

   ```bash
   gcloud services enable discoveryengine.googleapis.com --project=YOUR_PROJECT_ID
   ```

2. Grant IAM permissions to Discovery Engine service account:
   - Go to **IAM & Admin > IAM** in Cloud Console
   - Check **"Include Google-provided role grants"**
   - Find `service-PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com`
   - Add roles: **Vertex AI User** and **Vertex AI Viewer**

3. Wait 1-2 minutes for IAM propagation

4. Test again in Gemini Enterprise

### Agent not appearing in Gemini Enterprise

**Check registration:**
```bash
# The registration script prints all registered agents
# If your agent isn't listed, re-run the registration
python register_to_gemini_enterprise.py
```

**Verify agent resource name:**
```bash
# Ensure ADVISOR_RESOURCE_NAME in .env matches the deployed agent
gcloud ai reasoning-engines list --region=us-central1
```

### Error: "Incorrect API endpoint used"

This means location mismatch between app creation and agent registration.

**Solution:**
1. Delete the existing Gemini Enterprise app (if it exists)
2. Ensure `GOOGLE_CLOUD_LOCATION` in `.env` is correct
3. Re-run `register_to_gemini_enterprise.py`
4. The script automatically maps regions:
   - `us-*` → uses `us-discoveryengine.googleapis.com`
   - `eu-*` → uses `eu-discoveryengine.googleapis.com`
   - Other → uses `discoveryengine.googleapis.com`

### Registration fails with 403

**Verify your account has permissions:**
```bash
gcloud auth application-default login
gcloud auth login
```

**Check you have Discovery Engine Admin role:**
```bash
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member=user:YOUR_EMAIL \
  --role=roles/discoveryengine.admin
```

### Agent doesn't respond

**Verify all endpoints:**
```bash
# Test Bear Agent endpoint
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  $BEAR_ENDPOINT

# Test Bull Agent endpoint
curl -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  $BULL_ENDPOINT
```

## Clean Up

To remove the agent from Gemini Enterprise:

```python
from register_to_gemini_enterprise import delete_agent_from_gemini_enterprise

# Get agent resource name from registration response
agent_resource_name = "projects/.../agents/..."
project_number = "123456789"

delete_agent_from_gemini_enterprise(project_number, agent_resource_name)
```

To delete Agent Engines:

```bash
# Delete Financial Advisor
gcloud ai reasoning-engines delete ADVISOR_ENGINE_ID --region=us-central1

# Delete Bear Agent (if needed)
gcloud ai reasoning-engines delete BEAR_ENGINE_ID --region=us-central1

# Delete Bull Agent (if needed)
gcloud ai reasoning-engines delete BULL_ENGINE_ID --region=us-central1
```

## Next Steps

- **Lab 8**: Deploy custom AG-UI on Cloud Run for more control
- Explore Gemini Enterprise analytics and monitoring
- Add custom branding and styling to Gemini Enterprise
- Configure OAuth for user-specific data access
- Add more specialized agents to the system

## Key Learnings

1. **Gemini Enterprise Integration**: Simplified deployment with managed UI
2. **Agent Engine**: Scalable hosting for ADK agents
3. **A2A Protocol**: Enables agent-to-agent communication
4. **Multi-Agent Coordination**: Financial Advisor orchestrates specialized agents
5. **Session Management**: VertexAI services handle conversation history
6. **Tool Description**: Critical for Gemini Enterprise to know when to invoke your agent
7. **IAM Permissions**: Discovery Engine service account needs Vertex AI permissions
8. **Regional Endpoints**: Discovery Engine uses region-specific base URLs
9. **Streaming Requirement**: Gemini Enterprise requires `streaming_agent_run_with_events` method - use AdkApp deployment approach (not A2aAgent wrapper) to enable streaming
10. **Hybrid Architecture**: Use AdkApp for deployment + RemoteA2aAgent for A2A communication to satisfy both Gemini Enterprise streaming requirements and agent-to-agent coordination
