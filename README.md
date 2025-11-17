# Stock Scanner - Holdings Analysis Tool

A Python-based stock scanning strategy that analyzes your portfolio holdings and provides comprehensive trend analysis and performance metrics.

## Features

- **Trend Analysis**
  - Short-term trend (10-day moving average)
  - Long-term trend (50-day moving average)
  - Trend strength classification (STRONG, MODERATE, WEAK)

- **Performance Metrics**
  - 1-week percentage change
  - 2-week percentage change
  - 1-month percentage change

- **Visual Indicators**
  - Color-coded trends (Green=UP, Red=DOWN, Yellow=NEUTRAL)
  - Trend symbols (↑ ↓ →)
  - Position values and portfolio summary

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Born
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Configuration

Edit `holdings.json` to configure your stock holdings:

```json
{
  "holdings": [
    {
      "symbol": "AAPL",
      "name": "Apple Inc.",
      "shares": 100
    },
    {
      "symbol": "MSFT",
      "name": "Microsoft Corporation",
      "shares": 50
    }
  ]
}
```

### Fields:
- `symbol`: Stock ticker symbol (required)
- `name`: Company name (optional)
- `shares`: Number of shares owned (optional, used for position value calculation)

## Usage

Run the stock scanner:

```bash
python stock_scanner.py
```

The scanner will:
1. Load your holdings from `holdings.json`
2. Fetch historical price data for each stock
3. Calculate trends and percentage changes
4. Display a comprehensive analysis report

## Output

The scanner provides:
- Current price and position value for each holding
- Short-term (10-day) and long-term (50-day) trend analysis
- Percentage changes over 1 week, 2 weeks, and 1 month
- Portfolio summary with total value and trend distribution

## Trend Analysis Methodology

### Short-Term Trend (10-day)
- Uses a 10-day simple moving average (SMA)
- Compares current price to SMA with 2% threshold
- Analyzes recent 5-day slope for strength classification

### Long-Term Trend (50-day)
- Uses a 50-day simple moving average (SMA)
- Compares current price to SMA with 2% threshold
- Analyzes recent 5-day slope for strength classification

### Trend Strength
- **STRONG**: SMA slope > 3% over 5 days
- **MODERATE**: SMA slope between 1-3% over 5 days
- **WEAK**: SMA slope < 1% over 5 days

### Percentage Changes
- **1 Week**: Based on 5 trading days
- **2 Weeks**: Based on 10 trading days
- **1 Month**: Based on 21 trading days

## Data Source

Stock data is fetched using the Yahoo Finance API via the `yfinance` library.

## Requirements

- Python 3.7+
- Internet connection for fetching stock data
- Dependencies listed in `requirements.txt`

## Example Output

```
==================================================================================================
STOCK SCANNER - Holdings Analysis
Scan Date: 2025-11-17 14:30:00
==================================================================================================

Analyzing AAPL (Apple Inc.)...

──────────────────────────────────────────────────────────────────────────────────────────────────
AAPL - Apple Inc.
──────────────────────────────────────────────────────────────────────────────────────────────────
  Current Price: $182.50
  Shares: 100
  Position Value: $18,250.00

  Short-Term Trend (10-day): ↑ UP (STRONG)
  Long-Term Trend (50-day):  ↑ UP (MODERATE)

  Performance:
    1 Week:  +3.45%
    2 Weeks: +5.12%
    1 Month: +8.73%
```

## License

MIT License

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.
