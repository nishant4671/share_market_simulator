"""Data Fetcher utility module (template).
Purpose: Centralize logic for downloading and preprocessing market data.
Motivation: Keep data-fetching logic separate from decision logic for easier testing.
Technique: Wrap yfinance calls and add caching or local file fallbacks.
Requirements: `yfinance`, `pandas` for data operations.

Note: This is a placeholder module. Implement functions such as:
- `fetch_symbol(symbol, period)` - download from Yahoo Finance
- `fetch_multiple(symbols, period)` - batch download
- `load_local_cache(symbol)` - read from local CSV or parquet
"""

import pandas as pd
import yfinance as yf
from typing import Optional


def fetch_symbol(symbol: str, period: str = '1y') -> Optional[pd.DataFrame]:
    """Fetch historical data for a single symbol.
    
    Args:
        symbol: Stock ticker symbol (e.g., 'AAPL')
        period: '1y', '5d', etc.; passed to yfinance
    
    Returns:
        DataFrame with OHLCV data or None if fetch fails.
    """
    try:
        ticker = yf.Ticker(symbol)
        return ticker.history(period=period)
    except Exception as e:
        print(f'Error fetching {symbol}: {e}')
        return None
