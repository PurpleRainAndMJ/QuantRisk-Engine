import ccxt
import pandas as pd
import os

def fetch_binance_data(symbol='BTC/USDT', timeframe='1d', limit=1000):
    """Récupère les données historiques de Binance."""
    exchange = ccxt.binance()
    print(f"Récupération des données pour {symbol}...")
    
    # Récupération des OHLCV (Open, High, Low, Close, Volume)
    ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
    
    df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    
    # Sauvegarde dans le dossier data/
    if not os.path.exists('data'):
        os.makedirs('data')
        
    file_path = f"data/{symbol.replace('/', '_')}_data.csv"
    df.to_csv(file_path, index=False)
    print(f"Données sauvegardées dans {file_path}")
    return df

if __name__ == "__main__":
    fetch_binance_data()