import numpy as np
import pandas as pd

class PortfolioRiskManager:
    def __init__(self, returns_df):
        self.returns = returns_df # DataFrame avec plusieurs colonnes (BTC, ETH...)
        
    def get_portfolio_returns(self, weights):
        return self.returns.dot(weights)

    def calculate_parametric_var(self, weights, confidence=0.99):
        # Matrice de variance-covariance
        cov_matrix = self.returns.cov()
        port_std = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
        
        from scipy.stats import norm
        return norm.ppf(1 - confidence) * port_std