sales_index = "sales"
sales_body = {
  "mappings": {
    "properties": {
      "customer": {"type": "keyword"},
      "industry": {"type": "keyword"},
      "region":   {"type": "keyword"},
      "product":  {"type": "keyword"},
      "dealsize": {"type": "double"},
      "date":     {"type": "date"},
      "sales_rep":{"type": "keyword"},
      "status":   {"type": "keyword"}
    }
  }
}
client.indices.create(index=sales_index, body=sales_body)
