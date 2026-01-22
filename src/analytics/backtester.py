import numpy as np
from scipy.stats import chi2

class RiskBacktester:  # <--- Vérifie que c'est bien écrit comme ça
    def __init__(self, returns, var_series, confidence):
        self.returns = returns
        self.var_series = var_series
        self.alpha = 1 - confidence

    def kupiec_test(self):
        # On s'assure que var_series est un array de même taille que returns
        hits = (self.returns < self.var_series).sum()
        n = len(self.returns)
        p = self.alpha
        
        # Ratio de vraisemblance (Likelihood Ratio)
        obs_ratio = hits / n
        # Éviter les divisions par zéro ou log(0)
        if hits == 0: return {"hits": 0, "p_value": 1.0, "status": "Pass"}
        
        lr_num = (p**hits) * ((1-p)**(n-hits))
        lr_den = (obs_ratio**hits) * ((1-obs_ratio)**(n-hits))
        lr = -2 * np.log(lr_num / lr_den)
        
        p_value = 1 - chi2.cdf(lr, df=1)
        return {"hits": hits, "p_value": p_value, "status": "Pass" if p_value > 0.05 else "Fail"}