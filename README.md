# CS446: Search and Graphs on AWS

Amazon OpenSearch finds relevant passages. Amazon Neptune follows relationships. Amazon Bedrock Knowledge Bases (GraphRAG) uses both.

## Folders

| Folder | What is in it |
|---|---|
| `documents/` | The five files for the S3 bucket (Step 0) |
| `lab/` | The Dev Tools steps and the Neptune notebook cells. (`os_signed.py`, `connector.json`, `model.json` and the IAM/access-policy JSON files are an optional CloudShell alternative to the CloudFormation step.) |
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

1. S3: create a bucket `cs446-regdocs-yourname` in us-east-1 and upload the five files in `documents/`.
2. Bedrock: Knowledge Bases → arrow next to Create Managed KB → Unstructured Vector Store KB. Use your S3 bucket, Titan Text Embeddings V2, and Amazon Neptune Analytics (GraphRAG). Sync, then click Test, pick Amazon → Nova Pro, and ask a question.
3. OpenSearch: create the domain `cs446-search` (Standard create, see the slides). Turn on fine-grained access control with a master user (`cs446-admin` and your own password). Access policy: Only use fine-grained access control.
4. OpenSearch Dashboards (log in as the master user) → Security → Roles → `ml_full_access` → Manage mapping → Backend role `arn:aws:iam::YOUR-ACCOUNT-ID:role/LambdaInvokeOpenSearchMLCommonsRole` → Map.
5. AWS OpenSearch console (not Dashboards, which has its own Integrations page) → left menu → Integrations → Amazon Titan Text Embeddings through Amazon Bedrock → Configure public domain. In CloudFormation: your endpoint with `https://`, Model `amazon.titan-embed-text-v2:0` (the default is v1), acknowledge IAM, Create stack. Copy `ModelId` from the Outputs tab.
6. Dashboards → Dev Tools: run the requests in `lab/opensearch_devtools_steps.txt` with your ModelId.
7. Neptune: create the database `cs446-graph` and a notebook, then run the cells in `lab/neptune_notebook_cells.txt`.

Delete everything after the lab: OpenSearch, Neptune, the notebook, the Knowledge Base and its Neptune Analytics graph bill by the hour. Delete the CloudFormation stack too.
