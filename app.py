import os
import sys
import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt

# 1. Configuration du chemin pour éviter les erreurs d'import sur macOS
root_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "."))
if root_path not in sys.path:
    sys.path.insert(0, root_path)

from src.data.binance_connector import BinanceDataFetcher
from src.models.arch_models import VolatilityModel
from src.models.extreme_value import EVTEngine

# 2. Configuration de la page
st.set_page_config(page_title="QuantRisk Dashboard", layout="wide")
st.title("🛡️ Risk Analytics Engine")

# 3. Barre latérale (Sidebar)
st.sidebar.header("Paramètres du Modèle")
ticker = st.sidebar.selectbox("Actif", ["BTC/USDT", "ETH/USDT", "SOL/USDT"])
conf_level = st.sidebar.slider("Niveau de Confiance (α)", 0.90, 0.99, 0.99, step=0.01)
history_window = st.sidebar.slider("Fenêtre glissante (jours)", 20, 100, 30)

# 4. Chargement des données (avec cache pour la fluidité)
@st.cache_data(ttl=600)
def load_data(symbol):
    fetcher = BinanceDataFetcher()
    df = fetcher.get_historical_returns(symbol, limit=1000)
    # S'assurer que les pertes sont disponibles pour l'EVT
    df['losses'] = -df['returns'] 
    return df

data = load_data(ticker)

# 5. Calculs des métriques de risque
# Note: On ré-instancie les modèles avec le niveau de confiance choisi
garch_model = VolatilityModel(data['returns'])
evt_model = EVTEngine(data['returns']) # Assure-toi que EVTEngine prend 'returns' et calcule 'losses' en interne

var_garch = garch_model.forecast_garch_var(conf_level)
var_evt = evt_model.calculate_evt_var(conf_level)

# 6. Affichage des Métriques Clés
st.subheader(f"Indicateurs de Risque pour demain ({ticker})")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="VaR GARCH (Dynamique)", value=f"{var_garch:.2%}")
    st.caption("Prédit la perte max pour demain via la volatilité récente.")

with col2:
    st.metric(label="VaR EVT (Extrêmes)", value=f"{var_evt:.2%}")
    st.caption("Prédit la perte max basée sur les pires scénarios historiques.")

with col3:
    # Calcul de la VaR historique simple pour comparaison
    var_hist = data['returns'].quantile(1 - conf_level)
    st.metric(label="VaR Historique", value=f"{var_hist:.2%}")
    st.caption("Approche statistique classique sans modélisation.")

st.divider()

# 7. Graphique de Backtesting Visuel (Rendements vs VaR)
st.subheader(f"Visualisation du Risque : Rendements vs Seuil de Confiance {conf_level:.0%}")

# Calcul d'une VaR glissante pour l'affichage graphique
data['VaR_Rolling'] = data['returns'].rolling(window=history_window).quantile(1 - conf_level)

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(data['ts'], data['returns'], label='Rendements Quotidiens', color='#1f77b4', alpha=0.5)
ax.plot(data['ts'], data['VaR_Rolling'], label=f'Seuil VaR ({conf_level:.0%})', color='#ff4b4b', linestyle='--', linewidth=1.5)

# Colorer les violations (les fois où on a perdu plus que prévu)
violations = data[data['returns'] < data['VaR_Rolling']]
ax.scatter(violations['ts'], violations['returns'], color='red', label='Violations (Exceptions)', s=15)

# Style du graphique
ax.set_facecolor('#0e1117')
fig.patch.set_facecolor('#0e1117')
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
ax.legend(facecolor='#262730', edgecolor='white', labelcolor='white')
ax.set_title(f"Historique des Rendements et Ruptures de VaR", color='white')

st.pyplot(fig)

# 8. Analyse des échecs
nb_violations = len(violations)
pct_violations = (nb_violations / len(data)) * 100
st.info(f"💡 Analyse : Sur les 1000 derniers jours, le seuil de risque a été franchi **{nb_violations} fois** (soit {pct_violations:.2f}% du temps).")

st.write("---")
st.write("Le modèle **EVT** (Extreme Value Theory) est conçu pour capturer les 'Black Swans' que la loi normale ignore souvent.")