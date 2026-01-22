import numpy as np
import pandas as pd
from scipy.stats import norm

class RiskEngine:
    def __init__(self, returns):
        self.returns = returns.dropna()

    def historical_var(self, confidence=0.99):
        """VaR Historique : percentile pur des rendements passés."""
        return np.percentile(self.returns, (1 - confidence) * 100)

    def parametric_var(self, confidence=0.99):
        """VaR Paramétrique : basée sur la loi Normale."""
        mu = np.mean(self.returns)
        sigma = np.std(self.returns)
        return norm.ppf(1 - confidence, mu, sigma)

    def expected_shortfall(self, confidence=0.99):
        """ES (CVaR) : moyenne des pertes au-delà de la VaR."""
        var = self.historical_var(confidence)
        return self.returns[self.returns <= var].mean()

    def kupiec_test(self, confidence=0.99):
        """Test de backtesting simple (Kupiec Proportion of Failures)."""
        var = self.historical_var(confidence)
        exceptions = len(self.returns[self.returns < var])
        expected_exceptions = len(self.returns) * (1 - confidence)
        return exceptions, expected_exceptions