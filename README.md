# Product Returns and Refund Analysis

**Domain:** Retail and e-commerce

**Scope:** Python data merge, Oracle SQL return-rate queries by product and reason, and Power BI return KPIs, using the orders and returns tables.

## Problem Statement
An online retailer sells 20 products in 4 categories. Management cannot see which products and categories are returned most, why customers return them, or how reliable the return records are. This project merges the orders and returns tables, cleans them, and reports return KPIs through Python, Oracle SQL and Power BI.

## KPI Definitions
| KPI | Definition |
|---|---|
| Return Rate % | Units returned / units sold x 100 (per product, category, overall) |
| Top 5 Return Reasons | Reasons ranked by units returned |
| Refund Value | Units returned x unit price |
| Orphan Returns | Return rows whose order_id does not exist in orders |
| Partial Return | Return quantity lower than ordered quantity |
| Repeated Return | Same order line returned in more than one return row |

## ER Diagram
```mermaid
erDiagram
    PRODUCTS ||--o{ ORDERS : "sold in"
    ORDERS ||--o{ RETURNS : "returned as"
    PRODUCTS ||--o{ RETURNS : "of"
    PRODUCTS { number product_id PK
               varchar product_name
               varchar category }
    ORDERS { number order_id PK
             date order_date
             number customer_id
             number product_id FK
             number quantity
             number unit_price }
    RETURNS { number return_id PK
              number order_id FK
              number product_id FK
              date return_date
              number return_qty
              varchar reason }
    ORPHAN_RETURNS { number return_id PK
                     number order_id
                     number product_id
                     date return_date
                     number return_qty
                     varchar reason }
```

## Data Source
`python/generate_data.py` creates a reproducible dataset (synthetic, seed 2026): 20 products, 8,000 order lines, 929 return rows, dated from January 2026 onwards. It deliberately includes orphan returns, partial returns and repeated returns. To use a real dataset, replace the three CSV files in `data/` keeping the same column names.

## Project Files
| File | Purpose |
|---|---|
| `python/generate_data.py` | Creates the three CSV files in `data/` |
| `python/clean_merge.py` | Cleans, merges and calculates KPIs, writes `output/` |
| `sql/oracle_setup.sql` | Creates the Oracle tables |
| `sql/oracle_queries.sql` | Creates KPI views and runs checks |
| `docs/PowerBI_Guide.md` | Dashboard build steps |
| `requirements.txt` | Python dependencies |
| `dashboard/Returns_Dashboard.pbix` | Power BI dashboard |
| `dashboard/HCL_Project_Dashboard.pdf` | PDF export of the dashboard |

## Exception Handling
| Exception | How it is handled |
|---|---|
| Return without matching order | Saved to `orphan_returns.csv` and the `orphan_returns` table, excluded from rates |
| Partial return | Only the returned quantity is counted |
| Repeated return | Rows for one order line are added up, never above the ordered quantity |

## Power BI Dashboard
Open `dashboard/Returns_Dashboard.pbix`, or view the export in `dashboard/HCL_Project_Dashboard.pdf`.

| Page | Contents |
|---|---|
| Product Returns and Refund Analysis | Cards for units sold, units returned, return rate, refund value and orphan returns; return rate by category; top 5 return reasons; units returned by month; category and reason slicers |
| Product Details: Return Rates and Reasons | Category slicer; matrix that drills down from category to product; return reasons by category |
| Data Quality: Orphan Returns | Orphan return count, orphan return records and cleaning summary |

## SQL Views
| View | Shows |
|---|---|
| `v_return_rate_product` | Return rate per product |
| `v_return_rate_category` | Return rate per category |
| `v_return_reasons` | Reasons ranked by units returned |
| `v_reasons_by_product` | Units returned per product and reason |
| `v_monthly_returns` | Units returned per month |
| `v_orphan_returns` | Returns with no matching order |

## How to Run
First clone the repository:
```bash
git clone https://github.com/AniruddhaGupta03/HCL_PROJECT.git
cd HCL_PROJECT
```
1. `pip install -r requirements.txt`
2. `python python/generate_data.py`
3. `python python/clean_merge.py` (writes everything in `output/`)
4. In Oracle SQL Developer run, in order: `sql/oracle_setup.sql`, `output/insert_data.sql`, `sql/oracle_queries.sql`
5. Open `dashboard/Returns_Dashboard.pbix` in Power BI. To refresh, point the data source to your local `output/` folder

## Cleaning Rules
- Duplicate rows and nulls removed
- Returns with no matching order go to `orphan_returns.csv` and are excluded from rates
- Partial returns kept as is
- Repeated returns on one order line are summed; any quantity above the ordered quantity is capped
- Returns dated before the order date are rejected

## Test Cases
| Case | Handling | Result |
|---|---|---|
| Return without matching order | Moved to orphan table | 40 rows reported |
| Partial returns | Kept with actual quantity | 61 rows |
| Repeated returns | Capped at ordered quantity | 45 order lines, 42 excess rows removed |
| Return dated before order | Rejected | 0 found |
| Duplicate rows and nulls | Removed | 0 found |
| Manual check of 5 products | Pure-Python loop vs pandas | 5 of 5 PASS (`manual_verification.csv`) |

## Manual Verification (5 Products)
| Product ID | Units Sold | Units Returned | Manual Rate % | Pandas Rate % | Result |
|---|---|---|---|---|---|
| 1 | 567 | 45 | 7.94 | 7.94 | PASS |
| 6 | 586 | 70 | 11.95 | 11.95 | PASS |
| 8 | 535 | 110 | 20.56 | 20.56 | PASS |
| 11 | 560 | 51 | 9.11 | 9.11 | PASS |
| 16 | 590 | 51 | 8.64 | 8.64 | PASS |

## Results
- Return rows: 929 loaded, 847 kept after cleaning
- Units returned: 1,148 of 11,486 sold
- Overall return rate: 9.99%
- Total refund value: 2,563,302
- Highest product return rates: Jeans 21.53%, Sneakers 20.56%, Smartwatch 18.85%

| Category | Units Sold | Units Returned | Return Rate % |
|---|---|---|---|
| Clothing | 2,881 | 435 | 15.10 |
| Electronics | 2,752 | 288 | 10.47 |
| Home | 2,900 | 218 | 7.52 |
| Beauty | 2,953 | 207 | 7.01 |

| Rank | Return Reason | Units Returned |
|---|---|---|
| 1 | Defective Product | 234 |
| 2 | Wrong Size | 233 |
| 3 | Not As Described | 188 |
| 4 | Changed Mind | 182 |
| 5 | Damaged In Transit | 133 |

## Insights
1. Clothing has the highest return rate, about twice that of Home or Beauty. Wrong Size is its main cause (233 of 435 units), so a better size guide is the first thing to try.
2. Defective Product is the main reason in Electronics (156 of 288 units), which points to supplier quality checks.
3. Damaged In Transit is the main reason in Home (103 of 218 units), so packaging is worth reviewing.
4. 40 return rows (4.3% of all return rows) cannot be matched to an order, so the returns system needs order_id validation.

The data is synthetic, so these insights demonstrate the analysis and do not describe a real retailer.

## Acceptance Criteria
| Criteria | Where to check |
|---|---|
| Return rate per product and category correct | `return_rate_by_product.csv`, `return_rate_by_category.csv`, Oracle views |
| Top 5 return reasons shown | Dashboard page 1, `top_5_reasons.csv`, `v_return_reasons` |
| Orphan return rows reported | Dashboard page 3, `orphan_returns.csv`, `v_orphan_returns` (40 rows) |

## Deliverables
| Deliverable | File | Status |
|---|---|---|
| Problem statement and KPI definitions | this README | Done |
| ER diagram | this README | Done |
| Python cleaning script | `python/generate_data.py`, `python/clean_merge.py` | Done |
| Oracle SQL scripts (DDL, load, queries, views) | `sql/oracle_setup.sql`, `output/insert_data.sql`, `sql/oracle_queries.sql` | Done |
| Power BI dashboard with slicers and drill-down | `dashboard/Returns_Dashboard.pbix`, `dashboard/HCL_Project_Dashboard.pdf` | Done |
| Data-quality report | `output/data_quality_report.txt` | Done |
| Insights summary | this README | Done |
| README | `README.md` | Done |
| GitHub repository | https://github.com/AniruddhaGupta03/HCL_PROJECT | Done |
| Demo video | `video/Demo_Video.mp4` | Done |