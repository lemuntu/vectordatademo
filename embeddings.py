# pip install boto3 opensearch-py pandas
import pandas as pd, json, boto3, time
from opensearchpy import OpenSearch, RequestsHttpConnection, AWSV4SignerAuth

# --- set up clients ---
bedrock = boto3.client("bedrock-runtime", region_name=region)
credentials = boto3.Session().get_credentials()
auth = AWSV4SignerAuth(credentials, region, "aoss")
client = OpenSearch(
    hosts=[{"host": host, "port": 443}],
    http_auth=auth, use_ssl=True, verify_certs=True,
    connection_class=RequestsHttpConnection,
)

# --- load KB CSVs ---
kb = pd.read_csv("cyber_kb.csv")        # from your download location
faq = pd.read_csv("cyber_faq.csv")      # optional: ingest as extra docs

def titan_embed(text: str) -> list:
    body = {
      "inputText": text,
      "dimensions": 512,      # Titan v2 supports 256/512/1024
      "normalize": True
    }
    resp = bedrock.invoke_model(
      modelId="amazon.titan-embed-text-v2:0",
      body=json.dumps(body).encode("utf-8"),
      accept="application/json",
      contentType="application/json"
    )
    payload = json.loads(resp["body"].read())
    return payload["embedding"]  # 512 floats

# --- bulk index KB with vectors ---
from io import StringIO
bulk = StringIO()
for _, row in kb.iterrows():
    doc = {
      "doc_id": int(row["doc_id"]),
      "title": row["title"],
      "product": row["product"],
      "category": row["category"],
      "tags": row["tags"].split(","),
      "text": row["text"],
    }
    vec = titan_embed(f"{row['title']}\n\n{row['text']}")
    doc["text_vector"] = vec
    meta = {"index": {"_index": "kb-vectors", "_id": doc["doc_id"]}}
    bulk.write(json.dumps(meta)+"\n")
    bulk.write(json.dumps(doc)+"\n")

client.bulk(body=bulk.getvalue())
