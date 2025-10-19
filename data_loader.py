import pandas as pd
import yfinance as yf

def load_portfolio(csv_path):
    df = pd.read_csv(csv_path)  # Columns: Ticker, Quantity, Price
    return df

def fetch_prices(tickers, start='2024-01-01', end='2025-10-16'):
    data = yf.download(tickers, start=start, end=end)  # auto_adjust=True by default in newer yf versions
    if data is None or data.empty:
         raise ValueError("No data fetched. Check ticker symbols and date range.")

    if isinstance(data.columns, pd.MultiIndex):
        adj_close = data.loc[:, pd.IndexSlice['Close', :]]
        adj_close.columns = adj_close.columns.get_level_values(1)
    else:
        adj_close = data['Close'].to_frame()
        if isinstance(tickers, str):
            adj_close.columns = [tickers]
        else:
            adj_close.columns = [tickers[0]]

    return adj_close
