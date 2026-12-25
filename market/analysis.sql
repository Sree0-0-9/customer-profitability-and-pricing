-- Market observations are simulated separately; do not invent historical competitor quotes.
WITH price_panel AS (
 SELECT week,own,discounted_units,competitor_a,competitor_b,competitor_c,
        competitor_a+competitor_b+competitor_c
        -min(competitor_a,competitor_b,competitor_c)
        -max(competitor_a,competitor_b,competitor_c) AS benchmark
 FROM panel
)
SELECT *,own/benchmark-1.0 AS gap FROM price_panel ORDER BY week;
