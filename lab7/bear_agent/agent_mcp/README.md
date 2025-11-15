# Bear Agent MCP Tools

MCP (Model Context Protocol) tools for risk analysis and warning signal detection.

## Tools

### risk_scanner
Scans for potential downside risks and warning signals.

**Input:** Stock symbol (e.g., NVDA, AAPL)
**Output:** Risk analysis report with severity levels and potential impact

### divergence_detector
Detects bearish divergences and technical weakness signals.

**Input:** Stock symbol
**Output:** Divergence analysis with confidence levels

### exit_signal_monitor
Monitors for distribution patterns and provides exit recommendations.

**Input:** Stock symbol
**Output:** Exit signals and stop-loss recommendations

## Usage

### As MCP Server

```bash
python server.py
```

### Direct Import

```python
from tools import risk_scanner, divergence_detector, exit_signal_monitor

# Use in Pydantic AI agent
result = await risk_scanner("NVDA")
```

## Dependencies

See `requirements.txt`
