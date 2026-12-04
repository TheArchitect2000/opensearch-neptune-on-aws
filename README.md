# CS446: Search and Graphs on AWS

Amazon OpenSearch finds relevant passages. Amazon Neptune follows relationships. Amazon Bedrock Knowledge Bases (GraphRAG) uses both.

## Folders

| Folder | What is in it |
|---|---|
| `documents/` | The five files for the S3 bucket (Step 0) |
| `lab/` | IAM policies, the OpenSearch access policy, `os_signed.py`, `connector.json`, `model.json`, the Dev Tools steps and the Neptune notebook cells |
| `slides/` | The lecture slides as PDF |

## The documents

| File | What it is |
|---|---|
| `Q1A(R2)_Guideline.pdf` | ICH Q1A(R2): stability testing (2003, replaced) |
| `Q1B_Guideline.pdf` | ICH Q1B: photostability testing (1996, replaced) |
| `Q1E_Guideline.pdf` | ICH Q1E: evaluation of stability data (2003, replaced) |
| `ICH_Q1_Step4_FinalGuideline_2026.pdf` | ICH Q1: the new guideline that replaces them (2026) |
| `tabletx_product_sheet.txt` | Tablet X stability programme (fictional, written for this class) |

The four PDFs are ICH guidelines, © ICH, downloaded from https://database.ich.org (links in `documents/DOWNLOAD_LINKS.txt`). ICH allows its guidelines to be reproduced and shared with the ICH copyright acknowledged.

## Steps

1. IAM: create the role `cs446-opensearch-bedrock` with `lab/iam_trust_policy.json` and the inline policy `lab/iam_permission_policy.json`.
2. S3: create a bucket `cs446-regdocs-yourname` in us-east-1 and upload the five files in `documents/`.
3. OpenSearch: create the domain `cs446-search` (see the slides), with `lab/opensearch_access_policy.json`.
4. CloudShell: upload `lab/os_signed.py`, `lab/connector.json` and `lab/model.json`, put in your endpoint and account ID, then run:
   ```bash
   python3 os_signed.py POST /_plugins/_ml/connectors/_create connector.json
   python3 os_signed.py POST '/_plugins/_ml/models/_register?deploy=true' model.json
   ```
5. OpenSearch Dashboards → Dev Tools: run the requests in `lab/opensearch_devtools_steps.txt` with your model id.
6. Neptune: create the database `cs446-graph` and a notebook, then run the cells in `lab/neptune_notebook_cells.txt`.
7. Bedrock: create a Knowledge Base with Neptune Analytics (GraphRAG) on your S3 bucket, sync, and test it.

Delete everything after the lab: OpenSearch, Neptune, the notebook, the Knowledge Base and its Neptune Analytics graph bill by the hour.
