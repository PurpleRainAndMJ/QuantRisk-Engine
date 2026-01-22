from arch import arch_model
import numpy as np
from scipy.stats import t

class VolatilityModel:
    def __init__(self, returns):
        self.returns = returns * 100  # Mise à l'échelle pour la convergence

    def forecast_garch_var(self, confidence=0.99):
        # Utilisation de dist='t' pour Student
        model = arch_model(self.returns, vol='Garch', p=1, q=1, dist='t')
        res = model.fit(disp='off')
        
        forecast = res.forecast(horizon=1)
        cond_mean = forecast.mean.iloc[-1].values[0]
        cond_var = forecast.variance.iloc[-1].values[0]
        
        # Récupération des degrés de liberté (df) pour la loi de Student
        df = res.params['nu']
        
        # Calcul du quantile avec scipy.stats.t
        q = t.ppf(1 - confidence, df)
        
        var_forecast = (cond_mean + np.sqrt(cond_var) * q) / 100
        return var_forecast