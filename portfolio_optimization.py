from scipy.optimize import minimize
import numpy as np

def optimize_portfolio(expected_returns, cov_matrix):
    n = len(expected_returns)
    
    def neg_sharpe(weights):
        port_return = np.dot(weights, expected_returns)
        port_vol = np.sqrt(weights.T @ cov_matrix @ weights)
        return -port_return / port_vol if port_vol != 0 else 1e10
    
    constraints = ({'type': 'eq', 'fun': lambda x: np.sum(x) - 1})
    bounds = [(0, 1)] * n
    init_guess = np.array([1/n] * n)

    result = minimize(neg_sharpe, init_guess, bounds=bounds, constraints=constraints)
    return result.x if result.success else init_guess
