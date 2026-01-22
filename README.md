# 🛡️ QuantRisk-Engine: Advanced Market Risk Framework

**QuantRisk-Engine** est une plateforme professionnelle d'analyse et de modélisation du risque de marché appliquée aux crypto-actifs. Ce projet implémente des modèles de pointe pour surpasser les limites de la loi normale, en intégrant la volatilité dynamique et la théorie des valeurs extrêmes.

## 🚀 Fonctionnalités Clés

* **Extraction de Données Réelles** : Connecteur automatisé vers l'API **Binance** (via `ccxt`) pour récupérer des données OHLCV en temps réel.
* **Modélisation GARCH(1,1)** : Estimation de la volatilité conditionnelle avec distribution de Student-t pour capturer les *clusters* de volatilité et les queues épaisses.
* **Théorie des Valeurs Extrêmes (EVT)** : Utilisation de l'approche *Peak Over Threshold* (POT) et de la loi de Pareto Généralisée (GPD) pour modéliser les risques de "Cygne Noir".
* **Backtesting Statistique** : Implémentation du test de proportion d'échecs de **Kupiec** (Likelihood Ratio) pour valider la robustesse des modèles selon les standards bancaires.
* **Dashboard Streamlit** : Interface interactive permettant de visualiser les ruptures de VaR et de tester la sensibilité des modèles au niveau de confiance ($\alpha$).



---

## 📊 Méthodologies Implémentées

| Méthode | Type | Usage Idéal |
| :--- | :--- | :--- |
| **VaR Historique** | Non-paramétrique | Benchmark de base, aucune hypothèse sur la distribution. |
| **VaR GARCH(1,1)** | Dynamique | Adapté aux marchés à forte volatilité (Crypto-monnaies). |
| **VaR EVT (POT)** | Extrême | Gestion prudente, focus exclusif sur les krachs de marché. |

### Focus Mathématique : GARCH(1,1)
Le modèle estime la variance conditionnelle $\sigma_t^2$ pour refléter la persistance de la volatilité :
$$\sigma_t^2 = \omega + \alpha \epsilon_{t-1}^2 + \beta \sigma_{t-1}^2$$

---

## 📂 Architecture du Projet

Le projet respecte une structure modulaire pour faciliter la maintenance et les tests :

```text
QuantRisk-Engine/
├── src/
│   ├── data/           # Extraction de données (BinanceConnector)
│   ├── models/         # Moteurs de calcul (GARCH, EVT, Portfolio)
│   ├── analytics/      # Backtesting (Kupiec Test)
│   └── __init__.py
├── tests/              # Tests unitaires (Pytest)
├── app.py              # Dashboard Streamlit
├── main.py             # Script de diagnostic console
├── requirements.txt    # Dépendances (arch, ccxt, scipy, etc.)
└── README.md