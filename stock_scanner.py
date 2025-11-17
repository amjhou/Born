#!/usr/bin/env python3
"""
Stock Scanner - Analyze holdings with trend and percentage change metrics
"""

import json
import yfinance as yf
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import pandas as pd
from colorama import Fore, Style, init

# Initialize colorama for colored output
init(autoreset=True)


class StockScanner:
    """Scan stocks and analyze trends and percentage changes"""

    def __init__(self, holdings_file: str = "holdings.json"):
        """Initialize the scanner with holdings file"""
        self.holdings_file = holdings_file
        self.holdings = self._load_holdings()

    def _load_holdings(self) -> List[Dict]:
        """Load holdings from JSON file"""
        try:
            with open(self.holdings_file, 'r') as f:
                data = json.load(f)
                return data.get('holdings', [])
        except FileNotFoundError:
            print(f"{Fore.RED}Error: {self.holdings_file} not found")
            return []
        except json.JSONDecodeError:
            print(f"{Fore.RED}Error: Invalid JSON in {self.holdings_file}")
            return []

    def _calculate_trend(self, prices: pd.Series, period: int) -> Tuple[str, str]:
        """
        Calculate trend based on moving average
        Returns (trend_direction, trend_strength)
        """
        if len(prices) < period:
            return "UNKNOWN", "INSUFFICIENT_DATA"

        # Calculate simple moving average
        sma = prices.rolling(window=period).mean()
        current_price = prices.iloc[-1]
        sma_value = sma.iloc[-1]

        # Determine trend direction
        if current_price > sma_value * 1.02:  # 2% above SMA
            direction = "UP"
            color = Fore.GREEN
        elif current_price < sma_value * 0.98:  # 2% below SMA
            direction = "DOWN"
            color = Fore.RED
        else:
            direction = "NEUTRAL"
            color = Fore.YELLOW

        # Calculate trend strength based on slope of SMA
        if len(sma) >= 5:
            recent_sma = sma.iloc[-5:]
            slope = (recent_sma.iloc[-1] - recent_sma.iloc[0]) / recent_sma.iloc[0] * 100

            if abs(slope) > 3:
                strength = "STRONG"
            elif abs(slope) > 1:
                strength = "MODERATE"
            else:
                strength = "WEAK"
        else:
            strength = "MODERATE"

        return direction, strength

    def _calculate_percentage_change(self, prices: pd.Series, days: int) -> float:
        """Calculate percentage change over specified number of days"""
        if len(prices) < days + 1:
            return None

        old_price = prices.iloc[-(days + 1)]
        current_price = prices.iloc[-1]

        if old_price == 0:
            return None

        return ((current_price - old_price) / old_price) * 100

    def _format_percentage(self, pct: float) -> str:
        """Format percentage with color"""
        if pct is None:
            return f"{Fore.WHITE}N/A"

        color = Fore.GREEN if pct >= 0 else Fore.RED
        sign = "+" if pct >= 0 else ""
        return f"{color}{sign}{pct:.2f}%"

    def _format_trend(self, direction: str, strength: str) -> str:
        """Format trend with color and symbols"""
        if direction == "UP":
            symbol = "↑"
            color = Fore.GREEN
        elif direction == "DOWN":
            symbol = "↓"
            color = Fore.RED
        elif direction == "NEUTRAL":
            symbol = "→"
            color = Fore.YELLOW
        else:
            symbol = "?"
            color = Fore.WHITE

        return f"{color}{symbol} {direction} ({strength})"

    def scan_stocks(self):
        """Scan all stocks in holdings and display analysis"""
        if not self.holdings:
            print(f"{Fore.RED}No holdings found to scan")
            return

        print(f"\n{Fore.CYAN}{'='*100}")
        print(f"{Fore.CYAN}STOCK SCANNER - Holdings Analysis")
        print(f"{Fore.CYAN}Scan Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{Fore.CYAN}{'='*100}\n")

        results = []

        for holding in self.holdings:
            symbol = holding['symbol']
            name = holding.get('name', symbol)
            shares = holding.get('shares', 0)

            print(f"{Fore.WHITE}Analyzing {Fore.CYAN}{symbol}{Fore.WHITE} ({name})...")

            try:
                # Fetch historical data (90 days for long-term trend)
                ticker = yf.Ticker(symbol)
                end_date = datetime.now()
                start_date = end_date - timedelta(days=90)

                hist = ticker.history(start=start_date, end=end_date)

                if hist.empty:
                    print(f"{Fore.RED}  No data available for {symbol}\n")
                    continue

                prices = hist['Close']
                current_price = prices.iloc[-1]

                # Calculate trends
                short_term_trend = self._calculate_trend(prices, period=10)  # 10-day trend
                long_term_trend = self._calculate_trend(prices, period=50)   # 50-day trend

                # Calculate percentage changes
                pct_1w = self._calculate_percentage_change(prices, days=5)   # 1 week (5 trading days)
                pct_2w = self._calculate_percentage_change(prices, days=10)  # 2 weeks (10 trading days)
                pct_1m = self._calculate_percentage_change(prices, days=21)  # 1 month (21 trading days)

                # Store results
                result = {
                    'symbol': symbol,
                    'name': name,
                    'shares': shares,
                    'current_price': current_price,
                    'short_term_trend': short_term_trend,
                    'long_term_trend': long_term_trend,
                    'pct_1w': pct_1w,
                    'pct_2w': pct_2w,
                    'pct_1m': pct_1m
                }
                results.append(result)

            except Exception as e:
                print(f"{Fore.RED}  Error analyzing {symbol}: {str(e)}\n")
                continue

        # Display results
        self._display_results(results)

    def _display_results(self, results: List[Dict]):
        """Display formatted results"""
        if not results:
            print(f"{Fore.RED}No results to display\n")
            return

        print(f"\n{Fore.CYAN}{'='*100}")
        print(f"{Fore.CYAN}SCAN RESULTS")
        print(f"{Fore.CYAN}{'='*100}\n")

        for result in results:
            symbol = result['symbol']
            name = result['name']
            shares = result['shares']
            price = result['current_price']
            position_value = price * shares

            st_dir, st_str = result['short_term_trend']
            lt_dir, lt_str = result['long_term_trend']

            print(f"{Fore.WHITE}{'─'*100}")
            print(f"{Fore.CYAN}{symbol} - {name}")
            print(f"{Fore.WHITE}{'─'*100}")
            print(f"  Current Price: {Fore.WHITE}${price:.2f}")
            print(f"  Shares: {Fore.WHITE}{shares}")
            print(f"  Position Value: {Fore.WHITE}${position_value:,.2f}")
            print()
            print(f"  {Fore.YELLOW}Short-Term Trend (10-day): {self._format_trend(st_dir, st_str)}")
            print(f"  {Fore.YELLOW}Long-Term Trend (50-day):  {self._format_trend(lt_dir, lt_str)}")
            print()
            print(f"  {Fore.MAGENTA}Performance:")
            print(f"    1 Week:  {self._format_percentage(result['pct_1w'])}")
            print(f"    2 Weeks: {self._format_percentage(result['pct_2w'])}")
            print(f"    1 Month: {self._format_percentage(result['pct_1m'])}")
            print()

        print(f"{Fore.CYAN}{'='*100}\n")

        # Summary
        total_value = sum(r['current_price'] * r['shares'] for r in results)
        print(f"{Fore.YELLOW}Portfolio Summary:")
        print(f"  Total Holdings: {Fore.WHITE}{len(results)} stocks")
        print(f"  Total Value: {Fore.WHITE}${total_value:,.2f}")

        # Count trends
        up_count = sum(1 for r in results if r['short_term_trend'][0] == 'UP')
        down_count = sum(1 for r in results if r['short_term_trend'][0] == 'DOWN')
        neutral_count = sum(1 for r in results if r['short_term_trend'][0] == 'NEUTRAL')

        print(f"  Short-Term Trends: {Fore.GREEN}{up_count} UP {Fore.WHITE}| {Fore.RED}{down_count} DOWN {Fore.WHITE}| {Fore.YELLOW}{neutral_count} NEUTRAL")
        print()


def main():
    """Main entry point"""
    scanner = StockScanner()
    scanner.scan_stocks()


if __name__ == "__main__":
    main()
