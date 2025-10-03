def _update_all_prices(self, time_delta_minutes: int):
    dt = time_delta_minutes / (365 * 24 * 60)
    shocks = np.random.standard_normal(len(self.assets))
    correlated_shocks = np.linalg.cholesky(self.correlation_matrix) @ shocks
    
    for idx, (symbol, asset) in enumerate(self.assets.items()):
        drift = (self.drift_rate - 0.5 * asset.volatility**2) * dt
        diffusion = asset.volatility * np.sqrt(dt) * correlated_shocks[idx]
        asset.price *= np.exp(drift + diffusion)



