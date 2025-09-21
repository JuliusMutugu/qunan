# MES/ES Futures Trading Strategy for QuantConnect

A comprehensive algorithmic trading strategy for MES (Micro E-mini S&P 500) and ES (E-mini S&P 500) futures using multiple technical indicators.

## Strategy Overview

This strategy implements a sophisticated futures trading approach that combines multiple technical indicators to generate buy and sell signals for S&P 500 futures contracts.

### Technical Indicators Used
- **RSI (Relative Strength Index)** - 14-period for momentum analysis
- **SMA (Simple Moving Average)** - 20-period (short-term) and 50-period (long-term) for trend identification
- **EMA (Exponential Moving Average)** - 12-period for additional trend confirmation

### Trading Logic

#### Buy Signals
The strategy generates buy signals when:
- RSI is below 30 (oversold condition)
- At least 2 of the following bullish conditions are met:
  - Price is above 20-period SMA
  - 20-period SMA is above 50-period SMA (bullish trend)
  - Price is above 12-period EMA
  - RSI is recovering from oversold levels

#### Sell Signals
The strategy generates sell signals when:
- RSI is above 70 (overbought condition)
- At least 2 of the following bearish conditions are met:
  - Price is below 20-period SMA
  - 20-period SMA is below 50-period SMA (bearish trend)
  - Price is below 12-period EMA
  - RSI is declining from overbought levels

### Key Features

- **Futures Trading**: Focuses on MES (Micro E-mini S&P 500) contracts for lower margin requirements
- **Risk Management**: Conservative position sizing with 1 contract trades
- **Comprehensive Logging**: Detailed trade execution and portfolio status logging
- **Multi-Signal Confirmation**: Requires multiple indicators to align before trading
- **One-Year Backtest**: Optimized for 2024 performance analysis

## How to Use on QuantConnect

1. **Copy the Code**: Copy the entire content of `main.py`
2. **Create New Algorithm**: In QuantConnect, create a new algorithm
3. **Paste Code**: Replace the default code with the MES/ES futures strategy code
4. **Configure Backtest**: 
   - Start Date: January 1, 2024
   - End Date: December 31, 2024
   - Initial Cash: $100,000
5. **Run Backtest**: Execute the backtest and analyze results

## Strategy Parameters

| Parameter | Value | Description |
|-----------|-------|-------------|
| Starting Capital | $100,000 | Initial investment amount |
| Position Size | 1 Contract | Conservative futures position sizing |
| RSI Period | 14 | RSI calculation period |
| SMA Short | 20 | Short-term moving average period |
| SMA Long | 50 | Long-term moving average period |
| EMA Period | 12 | Exponential moving average period |
| RSI Oversold | 30 | RSI level considered oversold |
| RSI Overbought | 70 | RSI level considered overbought |
| Backtest Period | 2024 | One-year backtest period |

## Expected Performance Metrics

The strategy is designed to:
- Capture medium-term trends in S&P 500 futures
- Minimize false signals through multi-indicator confirmation
- Provide detailed performance analytics and logging
- Trade MES contracts for lower margin requirements and risk

## Code Structure

- `Initialize()`: Sets up the algorithm, futures contracts, indicators, and parameters
- `OnData()`: Main trading logic executed on each data point
- `GenerateBuySignal()`: Logic for identifying buy opportunities
- `GenerateSellSignal()`: Logic for identifying sell opportunities
- `LogPortfolioStatus()`: Periodic performance and status logging
- `OnOrderEvent()`: Handles order execution events
- `OnEndOfAlgorithm()`: Final performance summary

## Notes for QuantConnect Users

- The code is ready to run directly on QuantConnect's platform
- Trades MES (Micro E-mini S&P 500) futures for lower capital requirements
- ES futures symbol is also available but strategy focuses on MES
- No additional dependencies need to be installed
- All required libraries are imported via `AlgorithmImports`
- The strategy includes comprehensive logging for analysis
- Warm-up period ensures indicators are properly initialized
- One-year backtest period (2024) for focused analysis

## Customization Options

You can easily modify the strategy by adjusting:
- RSI overbought/oversold thresholds
- Moving average periods
- Contract position sizing (increase from 1 contract for more aggressive trading)
- Signal confirmation requirements
- Additional indicators or filters
- Switch between MES and ES contracts based on capital requirements

## Disclaimer

This strategy is for educational and backtesting purposes only. Futures trading involves substantial risk and is not suitable for all investors. Past performance does not guarantee future results. Always conduct thorough testing and risk assessment before deploying any trading strategy with real capital.
