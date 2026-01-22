import ccxt
import pandas as pd

class BinanceDataFetcher:
    def __init__(self):
        self.exchange = ccxt.binance()

    def get_historical_returns(self, symbol='BTC/USDT', timeframe='1d', limit=500):
        print(f"Fetching {limit} candles for {symbol}...")
        ohlcv = self.exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
        df = pd.DataFrame(ohlcv, columns=['ts', 'open', 'high', 'low', 'close', 'vol'])
        df['returns'] = df['close'].pct_change()
        return df.dropna()