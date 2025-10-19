import streamlit as st
import data_loader, portfolio_metrics, portfolio_optimization, ai_insight

st.title("AI-Powered Portfolio Analysis & Optimization")

csv_file = st.file_uploader("Upload portfolio CSV", type=["csv"])
if csv_file:
    portfolio = data_loader.load_portfolio(csv_file)
    st.write("Portfolio Data", portfolio)

    tickers = portfolio['Ticker'].tolist()
    try:
        prices = data_loader.fetch_prices(tickers)
    except ValueError as e:
        st.error(str(e))
    
    log_returns = portfolio_metrics.calculate_log_returns(prices)
    exp_returns, cov_matrix = portfolio_metrics.annualized_metrics(log_returns)
    
    weights = portfolio_optimization.optimize_portfolio(exp_returns.values, cov_matrix.values)
    
    st.write("Optimized Weights", dict(zip(tickers, weights)))
    total_value = portfolio_metrics.calculate_position_values(portfolio)
    st.write(f"Total Portfolio Value: ${total_value:,.2f}")

    insights = ai_insight.generate_insights(portfolio_metrics, weights)
    st.write("AI Insights", insights)
