# Customer profitability and pricing

**Sreenath Suman | Independent synthetic case.** Model a fictional NZ distributor's 2026 orders. No employer accounts or real customer data.

## Power BI dashboards

### Customer profitability by channel

[![Power BI: channel sales, contribution margins and loss making accounts with individual customer results](screenshots/Customer_Economics.png)](screenshots/Customer_Economics.png?raw=true)

### Pricing scenarios and demand

[![Power BI: estimated contribution, change from current pricing and demand under four quote scenarios](market/screenshots/Pricing_Scenarios.png)](market/screenshots/Pricing_Scenarios.png?raw=true)

## Data quality checks

All 996 order IDs and 30 customer IDs in the account summary were unique at their respective levels. Account sales, costs and contribution matched the pricing workbook.

## Start here

**New analysis:** [Competitor pricing and demand elasticity](market/README.md). Compare four renewal options across all 30 synthetic accounts in `market/Dashboard.html`. The independent market simulation tests volume assumptions rather than measuring actual client demand.

Open [Pricing.xlsx](Pricing.xlsx) in Excel and adjust the target margin on Summary. Check customer C15 against [the SQL analysis](economics.sql) before changing a discount.

[Download the complete project (ZIP)](https://github.com/Sree0-0-9/customer-profitability-and-pricing/archive/refs/heads/main.zip)

[Open the standalone Power BI report](PowerBI/Customer_Economics.pbix). The PBIX contains the refreshed synthetic snapshot and the revised Desktop layout.

[Open the pricing model](Pricing.xlsx). Thirty customers generated NZ$590,450.67 of sales and NZ$152,522.54 of contribution after product cost, freight and support. Six lost money. The weighted contribution margin is 25.83%, not an average of customer margins.

## What should change at renewal?

Start with C15. Its 32 orders delivered 278 units. Net sales were NZ$5,516.91 and direct costs NZ$6,110.07, a NZ$593.16 loss. At a 20% target, a constant volume quote needs at least NZ$27.48 per unit versus a list price of NZ$24.50. Simply withdrawing the discount does not meet the target. Test combining deliveries or agreeing a minimum order size first. Do not assume customers will accept any price change.

Change Summary C5 to change the target across accounts. On Accounts, a negative discount limit means the required rounded unit price exceeds list. The model divides cost by one less the target margin and then by units, rounding up to a cent. It does not assume a demand response or allocate corporate overhead.

Run `python build.py` to regenerate [996 orders](orders.csv) and [30 customer totals](economics.csv) with [SQLite SQL](economics.sql). Order values are NZ cents. SQL aggregates to dollars and reconciles the whole book. The Excel inputs combine freight and support. [Power BI](PowerBI/README.md) contains the same customers, measures and query for a CSV refresh.
