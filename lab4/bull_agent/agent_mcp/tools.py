"""Bull Agent MCP Tools - Opportunity analysis tools.

Explicit is better than implicit.
"""

import numpy as np
from fastmcp import FastMCP
from market_data import MarketDataGenerator

# Initialize MCP server
mcp = FastMCP("bull-agent-tools")

# Create global market data generator
market_generator = MarketDataGenerator()


@mcp.tool()
async def find_breakout_patterns(symbol: str) -> str:
    """Identify bullish breakout patterns and technical setups.

    Args:
        symbol: Stock symbol to analyze

    Returns:
        Breakout analysis report
    """
    prices = market_generator.generate_price_series(symbol, days=30)
    current_price = prices[-1]["close"]

    breakout_score = np.random.uniform(55, 85)

    result = f"""
BREAKOUT PATTERN ANALYSIS FOR {symbol}
{'='*40}
Current Price: ${current_price}
Breakout Score: {breakout_score:.1f}/100
Momentum: {"STRONG" if breakout_score > 70 else "MODERATE"}

Bullish Patterns:
[HIGH] Resistance Breakout
   Price breaking above key resistance
   Target: ${round(current_price * 1.08, 2)} (+8%)

[MED] Ascending Triangle
   Higher lows with resistance test
   Target: ${round(current_price * 1.10, 2)} (+10%)
"""

    return result


@mcp.tool()
async def momentum_screener(symbol: str) -> str:
    """Screen for stocks with strong upward momentum.

    Args:
        symbol: Stock symbol to analyze

    Returns:
        Momentum analysis report
    """
    prices = market_generator.generate_price_series(symbol, days=30)
    closes = [p["close"] for p in prices]
    rsi = market_generator._calculate_rsi(closes)

    momentum_score = np.random.uniform(60, 90)

    result = f"""
MOMENTUM ANALYSIS FOR {symbol}
{'='*40}
Momentum Score: {momentum_score:.1f}/100
Rating: {"VERY STRONG" if momentum_score > 80 else "STRONG"}
Trend: BULLISH

Momentum Factors:
• Healthy RSI at {rsi:.1f} - room to run
• MACD bullish crossover confirmed
• Volume surge - institutions accumulating
• Uptrend pattern intact
"""

    return result


@mcp.tool()
async def entry_signal_detector(symbol: str) -> str:
    """Detect optimal entry points for long positions.

    Args:
        symbol: Stock symbol to analyze

    Returns:
        Entry signal analysis
    """
    prices = market_generator.generate_price_series(symbol, days=30)
    current_price = prices[-1]["close"]

    entry_quality = np.random.uniform(60, 90)

    result = f"""
ENTRY SIGNAL ANALYSIS FOR {symbol}
{'='*40}
Current Price: ${current_price}
Entry Quality: {entry_quality:.1f}/100

Entry Signals:
[HIGH] Pullback to Support
   Quality entry at ${round(current_price * 0.98, 2)}
   Stop Loss: ${round(current_price * 0.95, 2)}
   Risk/Reward: 1:3

Position Sizing:
   Suggested: {"75-100%" if entry_quality > 80 else "50-75%"} of planned position
"""

    return result
