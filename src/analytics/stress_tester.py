class StressTester:
    def __init__(self, portfolio_value):
        self.portfolio_value = portfolio_value

    def apply_historical_scenario(self, scenario_name="FTX_Crash"):
        # Scénarios prédéfinis (chocs de marché historiques)
        scenarios = {
            "FTX_Crash": -0.25,        # -25% en une journée
            "Covid_Shock": -0.15,      # -15%
            "Stablecoin_Depeg": -0.50  # -50% (cas extrême)
        }
        
        drop = scenarios.get(scenario_name, 0)
        loss = self.portfolio_value * drop
        return {"scenario": scenario_name, "impact_percent": drop, "monetary_loss": loss}