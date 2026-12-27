# Competitor pricing and demand elasticity

**Sreenath Suman | Independent study | Synthetic data**

Python, SQLite, SciPy, statsmodels, Power BI and DAX. All amounts are NZD. No employer records or actual business outcomes.

## Would a higher price repair the C15 loss?

**-1.71 elasticity.** Returning C15 to list price covers direct costs but misses a 20% margin. Compare a new quote with the market and test the risk of losing volume.

At a 20% margin the required price is 19.6% above the synthetic benchmark. Estimated demand changes from 278 to 160 units. Test consolidated freight before requoting.

| Price basis | Per unit | Vs market | Units | Contribution |
|---|---|---|---|---|
| Current | $19.85 | -13.6% | 278 | -$593 |
| List | $24.50 | +6.7% | 194 | $489 |
| Market | $22.97 | +0.0% | 217 | $215 |
| Target | $27.47 | +19.6% | 160 | $877 |

All costs scale with units, including delivery and support. Volumes are expected values rounded for display. This is a sensitivity test, not a validated customer forecast.

## Power BI dashboard

[![Power BI: estimated contribution, change from current pricing and demand under four quote scenarios](screenshots/Pricing_Scenarios.png)](screenshots/Pricing_Scenarios.png?raw=true)

## Data quality checks

All 120 customer and quote combinations were unique. The 30 current quotes had zero change against themselves. The sensitivity file contains separate assumptions, not extra customers.

## Explore

![Competitor pricing and demand elasticity dashboard](Preview.png)

Open **Dashboard.html** locally in a browser. No login, connection or Python installation is needed to use it. Compare C15 at current, list and target prices. Change the demand response and switch customers to see the effect on volume and contribution.

## How the analysis works

1. Reconciled 996 order IDs and 30 customer contributions to the existing case. The order file has no historical market series. A separate fictional 104 week panel varies the price independently and simulates three like for like offers per week.
2. OLS of log weekly units on log own price and log median competitor price gave elasticity -1.71 (95% HC3 interval -1.84 to -1.57). This is a synthetic pooled response, not measured C15 behaviour.
3. Reference = median of the last 13 weekly medians. Scenario units = base units times (quote / base price) raised to the elasticity. Target price = direct cost per unit / 0.8. Calculations use unrounded prices, unlike the original cent ceiling.
4. The response scenarios use coefficient interval endpoints, not prediction limits. Check the in_range flag for extrapolation and pilot changes with real quotes. The market series cannot validate the original distributor assumptions.

## Reproduce and check

Use Python 3.12 in a fresh environment in this directory. Keep this folder beside the original orders.csv and economics.csv. The build checks their reconciliation. The seeded generator in [build.py](build.py) creates inputs in memory. [analysis.sql](analysis.sql) runs in SQLite. Assertions stop the build on failed checks.

~~~sh
python -m pip install -r requirements.txt
python build.py
~~~

Result tables: [market_weeks](results/market_weeks.csv), [regression](results/regression.csv), [sensitivity](results/sensitivity.csv), [summary](results/summary.csv). Summary grain: one row per customer and scenario. Rates in CSV files are proportions, not percentages. The HTML, Power BI source and this overview are generated. Edit the sources before rebuilding.

## Power BI

[Open the standalone Power BI report](PowerBI/Pricing_Scenarios.pbix). The PBIX contains the refreshed synthetic snapshot and the revised Desktop layout. Rebuilding the source does not update this snapshot.

Open PowerBI/Study.pbip with its Report and SemanticModel folders intact. Refresh the embedded summary and compare the table with [the SQL and Python output](results/summary.csv). [Measures.dax](PowerBI/Measures.dax) is a grouped query. Where alternative scenarios, stages or cohort ages repeat the same population, measures suppress misleading totals. For a live CSV connection set the text parameter SourcePath to the absolute path of summary.csv and use [the optional query](PowerBI/Refresh-from-CSV.pq).

The Power BI report shows the core summary, not every diagnostic in the HTML.
