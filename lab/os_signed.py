# Send one signed (SigV4) request to your OpenSearch domain, as your IAM user.
# Run it in AWS CloudShell:   python3 os_signed.py METHOD PATH [body.json]
# Example:  python3 os_signed.py POST /_plugins/_ml/connectors/_create connector.json
import sys, urllib.request, urllib.error, boto3
from botocore.auth import SigV4Auth
from botocore.awsrequest import AWSRequest

ENDPOINT = "PASTE-YOUR-DOMAIN-ENDPOINT-HERE"   # e.g. search-cs446-search-abc123.us-east-1.es.amazonaws.com (no https://)
REGION = "us-east-1"

method, path = sys.argv[1], sys.argv[2]
body = open(sys.argv[3], "rb").read() if len(sys.argv) > 3 else None
url = f"https://{ENDPOINT}{path.replace(',', '%2C')}"   # commas must be encoded for the signature
req = AWSRequest(method=method, url=url, data=body, headers={"Content-Type": "application/json"})
SigV4Auth(boto3.Session().get_credentials(), "es", REGION).add_auth(req)
r = urllib.request.Request(url, data=body, method=method, headers=dict(req.headers))
try:
    with urllib.request.urlopen(r) as resp:
        print(resp.status, resp.read().decode())
except urllib.error.HTTPError as e:
    print(e.code, e.read().decode())
