# Python (opensearch-py) – connect & create index
from opensearchpy import OpenSearch, RequestsHttpConnection, AWSV4SignerAuth
import boto3, json

region = "us-east-1"
service = "aoss"  # Note: 'aoss' for Serverless
host = "<your-collection-endpoint>"  # e.g., abcdefg123456.us-east-1.aoss.amazonaws.com

credentials = boto3.Session().get_credentials()
auth = AWSV4SignerAuth(credentials, region, service)

client = OpenSearch(
    hosts=[{"host": host, "port": 443}],
    http_auth=auth,
    use_ssl=True,
    verify_certs=True,
    connection_class=RequestsHttpConnection,
)

kb_index = "kb-vectors"
kb_body = {
  "settings": { "index": { "knn": True }},  # enable k-NN
  "mappings": {
    "properties": {
      "doc_id":   {"type": "keyword"},
      "title":    {"type": "text"},
      "product":  {"type": "keyword"},
      "category": {"type": "keyword"},
      "tags":     {"type": "keyword"},
      "text":     {"type": "text"},
      "text_vector": {
        "type": "knn_vector",
        "dimension": 512,
        "method": { "engine": "faiss", "space_type": "cosinesimil" }
      }
    }
  }
}

client.indices.create(index=kb_index, body=kb_body)
