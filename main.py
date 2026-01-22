from src.data_loader import fetch_binance_data
from src.risk_metrics import RiskEngine

# 1. Get Data
df = fetch_binance_data('BTC/USDT')
df['returns'] = df['close'].pct_change()

# 2. Compute Risk
engine = RiskEngine(df['returns'])
var_99 = engine.historical_var(0.99)
es_99 = engine.expected_shortfall(0.99)

print(f"--- Résultats BTC (99% confidence) ---")
print(f"VaR Historique : {var_99:.2%}")
print(f"Expected Shortfall : {es_99:.2%}")