import pandas as pd, json
from io import StringIO

sales = pd.read_csv("cyber_sales.csv")
bulk = StringIO()
for i, row in sales.iterrows():
    meta = {"index": {"_index": "sales", "_id": i+1}}
    body = {
      "customer": row["customer"],
      "industry": row["industry"],
      "region": row["region"],
      "product": row["product"],
      "dealsize": float(row["dealsize"]),
      "date": row["date"],
      "sales_rep": row["sales_rep"],
      "status": row["status"]
    }
    bulk.write(json.dumps(meta)+"\n")
    bulk.write(json.dumps(body)+"\n")

client.bulk(body=bulk.getvalue())
