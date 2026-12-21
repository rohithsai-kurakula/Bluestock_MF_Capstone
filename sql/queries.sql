-- Q1 Top 5 funds by AUM
SELECT scheme_name, fund_house, aum_crore FROM scheme_performance ORDER BY aum_crore DESC LIMIT 5;

-- Q2 Average NAV per month
SELECT substr(date,1,7) AS month, ROUND(AVG(nav),2) AS avg_nav FROM nav_history GROUP BY month ORDER BY month;

-- Q3 SIP inflow trend
SELECT month, sip_inflow_crore, yoy_growth_pct FROM monthly_sip_inflows ORDER BY month;

-- Q4 Transactions by type
SELECT transaction_type, COUNT(*) AS txn_count, SUM(amount_inr) AS total_amount FROM investor_transactions GROUP BY transaction_type;

-- Q5 Top states by investment
SELECT state, COUNT(*) AS txn_count, SUM(amount_inr) AS total_amount FROM investor_transactions GROUP BY state ORDER BY total_amount DESC LIMIT 10;

-- Q6 Funds with expense ratio < 1%
SELECT scheme_name, category, expense_ratio_pct FROM fund_master WHERE expense_ratio_pct < 1 ORDER BY expense_ratio_pct;

-- Q7 Best 3yr return funds
SELECT scheme_name, category, return_3yr_pct, sharpe_ratio FROM scheme_performance ORDER BY return_3yr_pct DESC LIMIT 10;

-- Q8 Category-wise avg return (JOIN)
SELECT f.category, COUNT(*) AS funds, ROUND(AVG(s.return_3yr_pct),2) AS avg_3yr FROM fund_master f JOIN scheme_performance s ON f.amfi_code=s.amfi_code GROUP BY f.category;

-- Q9 Top sectors in portfolios
SELECT sector, ROUND(SUM(weight_pct),2) AS total_weight, COUNT(DISTINCT amfi_code) AS funds FROM portfolio_holdings GROUP BY sector ORDER BY total_weight DESC LIMIT 10;

-- Q10 Latest AUM by fund house
SELECT fund_house, aum_lakh_crore, num_schemes FROM aum_by_fund_house WHERE date=(SELECT MAX(date) FROM aum_by_fund_house) ORDER BY aum_lakh_crore DESC;