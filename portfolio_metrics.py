import numpy as np

def calculate_position_values(portfolio):
    portfolio['Position Value'] = portfolio['Quantity'] * portfolio['Price']
    return portfolio['Position Value'].sum()

def calculate_log_returns(price_data):
    return np.log(price_data / price_data.shift(1))

def annualized_metrics(log_returns):
    mean_returns = log_returns.mean() * 252
    cov_matrix = log_returns.cov() * 252
    return mean_returns, cov_matrix
