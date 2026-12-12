import numpy as np
import pandas as pd
import os
os.makedirs("data", exist_ok=True)
rng = np.random.default_rng(2026)
os.makedirs("output", exist_ok=True)
products = pd.DataFrame({
    "product_id": range(1, 21),
    "product_name": ["Wireless Earbuds", "Smartwatch", "Phone Case", "Power Bank", "Bluetooth Speaker",
                     "T-Shirt", "Jeans", "Sneakers", "Jacket", "Backpack",
                     "Cookware Set", "Bedsheet Set", "Table Lamp", "Water Bottle", "Wall Clock",
                     "Face Cream", "Shampoo", "Perfume", "Lipstick", "Sunscreen"],
    "category": ["Electronics"] * 5 + ["Clothing"] * 5 + ["Home"] * 5 + ["Beauty"] * 5,
})
price = [2199, 6499, 399, 1399, 2799, 549, 1699, 3299, 3799, 1299, 2999, 1999, 999, 449, 749, 649, 399, 2199, 549, 499]
base_rate = [0.10, 0.17, 0.06, 0.09, 0.12, 0.12, 0.20, 0.19, 0.14, 0.08, 0.07, 0.10, 0.09, 0.04, 0.07, 0.08, 0.05, 0.11, 0.07, 0.06]
reasons = {
    "Electronics": (["Defective Product", "Not as Described", "Changed Mind", "Late Delivery", "Wrong Item"], [0.5, 0.2, 0.15, 0.05, 0.1]),
    "Clothing": (["Wrong Size", "Not as Described", "Changed Mind", "Defective Product", "Wrong Item"], [0.5, 0.15, 0.15, 0.1, 0.1]),
    "Home": (["Damaged in Transit", "Not as Described", "Changed Mind", "Defective Product", "Wrong Item"], [0.35, 0.2, 0.15, 0.2, 0.1]),
    "Beauty": (["Allergic Reaction", "Not as Described", "Changed Mind", "Damaged in Transit", "Wrong Item"], [0.3, 0.2, 0.25, 0.15, 0.1]),
}

n = 8000
orders = pd.DataFrame({
    "order_id": range(10001, 10001 + n),
    "order_date": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 365, n), unit="D"),
    "customer_id": rng.integers(1, 2001, n),
    "product_id": rng.integers(1, 21, n),
    "quantity": rng.choice([1, 2, 3], n, p=[0.65, 0.25, 0.10]),
})
orders["unit_price"] = orders["product_id"].map(dict(zip(range(1, 21), price)))
orders["order_date"] = orders["order_date"].dt.strftime("%Y-%m-%d")

rows = []
for o in orders.itertuples():
    if rng.random() < base_rate[o.product_id - 1]:
        cat = products.loc[o.product_id - 1, "category"]
        r, p = reasons[cat]
        qty = o.quantity if rng.random() < 0.7 else int(rng.integers(1, o.quantity + 1))
        d = pd.to_datetime(o.order_date) + pd.Timedelta(days=int(rng.integers(2, 30)))
        rows.append([o.order_id, o.product_id, d.strftime("%Y-%m-%d"), qty, rng.choice(r, p=p)])
        if rng.random() < 0.05:
            d2 = d + pd.Timedelta(days=int(rng.integers(1, 10)))
            rows.append([o.order_id, o.product_id, d2.strftime("%Y-%m-%d"), 1, rng.choice(r, p=p)])

returns = pd.DataFrame(rows, columns=["order_id", "product_id", "return_date", "return_qty", "reason"])
orph = pd.DataFrame({
    "order_id": rng.integers(90001, 99999, 40),
    "product_id": rng.integers(1, 21, 40),
    "return_date": ["2026-06-15"] * 40,
    "return_qty": 1,
    "reason": rng.choice(["Changed Mind", "Wrong Item", "Defective Product"], 40),
})
returns = pd.concat([returns, orph]).sample(frac=1, random_state=1).reset_index(drop=True)
returns.insert(0, "return_id", range(5001, 5001 + len(returns)))

products.to_csv("data/products.csv", index=False)
orders.to_csv("data/orders.csv", index=False)
returns.to_csv("data/returns.csv", index=False)
print(len(products), len(orders), len(returns))