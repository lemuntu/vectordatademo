q = "How do I configure SSO for the email security gateway in Okta?"
q_vec = titan_embed(q)

resp = client.search(
  index="kb-vectors",
  body={
    "size": 5,
    "query": {
      "knn": {
        "text_vector": {
          "vector": q_vec,
          "k": 5,
          "num_candidates": 100
        }
      }
    },
    "post_filter": { "term": {"product": "Email Security"} }  # optional
  }
)
for hit in resp["hits"]["hits"]:
    print(hit["_score"], hit["_source"]["title"])
