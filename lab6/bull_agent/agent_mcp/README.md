# Bull Agent MCP Tools

MCP (Model Context Protocol) tools for opportunity analysis and bullish pattern detection.

## Tools

### find_breakout_patterns
Identifies bullish breakout patterns and technical setups.

**Input:** Stock symbol
**Output:** Breakout pattern analysis with price targets

### momentum_screener
Screens for stocks with strong upward momentum.

**Input:** Stock symbol
**Output:** Momentum analysis with rating and factors

### entry_signal_detector
Detects optimal entry points for long positions.

**Input:** Stock symbol
**Output:** Entry signals with risk/reward analysis and position sizing

## Usage

### As MCP Server

```bash
python server.py
```

### Direct Import

```python
from tools import find_breakout_patterns, momentum_screener, entry_signal_detector

# Use in ADK agent
result = await find_breakout_patterns("AAPL")
```

## Dependencies

See `requirements.txt`
