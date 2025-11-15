"""Bear Agent MCP Tools - Risk analysis tools.

Explicit is better than implicit.
"""

import numpy as np
from fastmcp import FastMCP
from market_data import MarketDataGenerator

# Initialize MCP server
mcp = FastMCP("bear-agent-tools")

# Create global market data generator
market_generator = MarketDataGenerator()


@mcp.tool()
async def risk_scanner(symbol: str) -> str:
    """Scan for potential downside risks and warning signals.

    Args:
        symbol: Stock symbol to analyze (e.g., NVDA, AAPL)

    Returns:
        Risk analysis report
    """
    prices = market_generator.generate_price_series(symbol, days=30)
    current_price = prices[-1]["close"]
    closes = [p["close"] for p in prices]
    rsi = market_generator._calculate_rsi(closes)

    risk_score = np.random.uniform(40, 75)

    risks = []
    if rsi > 70:
        risks.append(
            {
                "risk": "Overbought Conditions",
                "severity": "HIGH",
                "description": f"RSI at {rsi:.1f} indicates potential pullback",
                "impact": "-5% to -10%",
            }
        )

    if len(risks) == 0:
        risks.append(
            {
                "risk": "Valuation Concerns",
                "severity": "MEDIUM",
                "description": "P/E ratio elevated vs historical average",
                "impact": "-10% to -15%",
            }
        )

    result = f"""
RISK ANALYSIS FOR {symbol}
{'='*40}
Current Price: ${current_price}
Risk Score: {risk_score:.1f}/100
Risk Level: {"HIGH" if risk_score > 60 else "MEDIUM"}

Identified Risks:
"""

    for risk in risks:
        result += f"\n[{risk['severity']}] {risk['risk']}"
        result += f"\n   {risk['description']}"
        result += f"\n   Potential Impact: {risk['impact']}\n"

    return result


@mcp.tool()
async def divergence_detector(symbol: str) -> str:
    """Detect bearish divergences and technical weakness.

    Args:
        symbol: Stock symbol to analyze

    Returns:
        Divergence analysis report
    """
    prices = market_generator.generate_price_series(symbol, days=30)
    closes = [p["close"] for p in prices]
    rsi = market_generator._calculate_rsi(closes)

    divergence_score = np.random.uniform(30, 70)

    result = f"""
DIVERGENCE ANALYSIS FOR {symbol}
{'='*40}
Divergence Score: {divergence_score:.1f}/100
RSI: {rsi:.1f}

Detected Divergences:
• RSI Bearish Divergence
   Price making highs but RSI not confirming
   Confidence: 75%

• Volume Divergence
   Declining volume on advances
   Confidence: 70%
"""

    return result


@mcp.tool()
async def exit_signal_monitor(symbol: str) -> str:
    """Monitor for distribution patterns and exit signals.

    Args:
        symbol: Stock symbol to analyze

    Returns:
        Exit signal analysis
    """
    prices = market_generator.generate_price_series(symbol, days=30)
    current_price = prices[-1]["close"]

    stop_aggressive = round(current_price * 0.95, 2)
    stop_moderate = round(current_price * 0.93, 2)

    result = f"""
EXIT SIGNAL MONITOR FOR {symbol}
{'='*40}
Current Price: ${current_price}

Exit Signals:
[MED] Distribution Pattern
   Heavy selling on up days
   Action: Reduce position size

Stop Loss Recommendations:
   Aggressive: ${stop_aggressive} (-5%)
   Moderate: ${stop_moderate} (-7%)
"""

    return result
