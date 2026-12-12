# Power BI Steps
 
## 1. Load data
Home > Get Data > Text/CSV. Load from the `output` folder:
`returns_fact.csv`, `orders_clean.csv`, `return_rate_by_product.csv`, `orphan_returns.csv`.
(Or Get Data > Oracle Database and load the views from `oracle_queries.sql`.)
 
## 2. Relationships (Model view)
- `return_rate_by_product[product_id]` 1 to many `orders_clean[product_id]`
- `return_rate_by_product[product_id]` 1 to many `returns_fact[product_id]`
 
`orphan_returns` is not linked to other tables.
 
## 3. Measures (New measure)
```
Units Sold = SUM(orders_clean[quantity])
Units Returned = SUM(returns_fact[return_qty])
Return Rate % = DIVIDE([Units Returned], [Units Sold]) * 100
Refund Value = SUM(returns_fact[refund_amount])
Orphan Returns = COUNTROWS(orphan_returns)
```
 
## 4. Page 1: Overview
- KPI cards: Units Sold, Units Returned, Return Rate %, Refund Value, Orphan Returns
- Bar chart: category vs Return Rate %
- Bar chart: reason vs Units Returned, Top N filter = 5
- Line chart: return_date (month) vs Units Returned
- Slicers: category, reason (leave unselected before saving or exporting)
 
## 5. Page 2: Product Details
- Matrix: category > product_name in rows (drill down), Units Sold, Return Rate %, Units Returned in values
- Column chart: reason vs Units Returned, by category
- Slicer: category
 
## 6. Page 3: Data Quality
- Table of `orphan_returns` with all columns
- Card: Orphan Returns
- Text box: cleaning summary (orphans 40, repeated order lines 45, excess rows removed 42, partial returns 61)
 
Save as `Returns_Dashboard.pbix`.
 