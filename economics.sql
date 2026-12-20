-- Monetary source amounts in NZ cents; visits is a count, not an allocation weight.
CREATE TABLE orders (
    order_id TEXT PRIMARY KEY, customer TEXT NOT NULL, channel TEXT NOT NULL,
    units INTEGER CHECK(units > 0), list_cents INTEGER, discount_cents INTEGER,
    goods_cents INTEGER, freight_cents INTEGER, service_cents INTEGER
);
CREATE VIEW totals AS
SELECT customer,channel,count(*) AS visits,sum(units) AS units,
       sum(list_cents)/100.0 AS gross, sum(discount_cents)/100.0 AS discount,
       sum(goods_cents)/100.0 AS goods, sum(freight_cents)/100.0 AS freight,
       sum(service_cents)/100.0 AS support
FROM orders GROUP BY customer,channel;

CREATE VIEW economics AS
WITH costs AS (
    SELECT *,round(gross-discount,2) AS revenue,
    round(goods+freight+support,2) AS direct_cost FROM totals
)
SELECT *, round(revenue-direct_cost,2) AS contribution,
       round((revenue-direct_cost)/NULLIF(revenue,0),6) AS margin
FROM costs;
