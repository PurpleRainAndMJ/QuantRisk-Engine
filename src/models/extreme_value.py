import numpy as np
import pandas as pd
from scipy.stats import genpareto

class EVTEngine:
    def __init__(self, returns):
        self.losses = -returns  # On travaille sur les pertes (positives)
    
    def calculate_evt_var(self, confidence=0.99, threshold_quantile=0.95):
        # Définition du seuil (u)
        u = np.percentile(self.losses, threshold_quantile * 100)
        exceedances = self.losses[self.losses > u] - u
        
        # Fit de la distribution de Pareto Généralisée (GPD)
        shape, loc, scale = genpareto.fit(exceedances)
        
        # Formule de la VaR EVT
        n = len(self.losses)
        nu = len(exceedances)
        p = 1 - confidence
        
        var_evt = u + (scale / shape) * (((p * n / nu)**(-shape)) - 1)
        return -var_evt # On repasse en rendement