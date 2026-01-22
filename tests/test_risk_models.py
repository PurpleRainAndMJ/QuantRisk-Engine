import pytest
import numpy as np
import pandas as pd
from src.models.arch_models import VolatilityModel
from src.models.extreme_value import EVTEngine

@pytest.fixture
def dummy_returns():
    """Génère des rendements fictifs (loi normale) pour les tests."""
    np.random.seed(42)
    return pd.Series(np.random.normal(0, 0.02, 1000))

def test_garch_sensitivity(dummy_returns):
    """Vérifie que la VaR GARCH réagit au changement de confiance."""
    model = VolatilityModel(dummy_returns)
    var_95 = model.forecast_garch_var(0.95)
    var_99 = model.forecast_garch_var(0.99)
    
    # La VaR 99% doit être une perte plus grande (donc plus petite numériquement) que la 95%
    assert var_99 < var_95, f"Erreur: VaR 99% ({var_99}) >= VaR 95% ({var_95})"

def test_evt_sensitivity(dummy_returns):
    """Vérifie que la VaR EVT réagit au changement de confiance."""
    model = EVTEngine(dummy_returns)
    var_95 = model.calculate_evt_var(0.95)
    var_99 = model.calculate_evt_var(0.99)
    
    assert var_99 < var_95, f"Erreur: EVT 99% ({var_99}) >= EVT 95% ({var_95})"

def test_evt_vs_garch(dummy_returns):
    """Vérifie que les deux modèles ne renvoient pas exactement la même chose."""
    v_model = VolatilityModel(dummy_returns)
    e_model = EVTEngine(dummy_returns)
    
    var_g = v_model.forecast_garch_var(0.99)
    var_e = e_model.calculate_evt_var(0.99)
    
    assert var_g != var_e, "Les modèles GARCH et EVT ne devraient pas être identiques."