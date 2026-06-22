# Cost Analysis

## Objective

The goal of this project was to build a cost-efficient Retrieval-Augmented Generation (RAG) system using open-source components while maintaining acceptable retrieval quality and low latency.

---

## Local ChromaDB Deployment

The system uses:

* ChromaDB
* SentenceTransformers (all-MiniLM-L6-v2)
* Local persistent storage
* FastAPI

Infrastructure requirements:

* CPU-only execution
* Local disk storage
* No managed vector database subscription

### Estimated Monthly Cost

| Dataset Size | ChromaDB Cost         |
| ------------ | --------------------- |
| 100K vectors | ~$0                   |
| 1M vectors   | ~$0                   |
| 10M vectors  | ~$5–10 (storage only) |

---

## Managed Vector Database Comparison

Approximate costs for managed vector databases:

| Dataset Size | ChromaDB     | Managed Vector DB |
| ------------ | ------------ | ----------------- |
| 100K vectors | ~$0          | ~$20/month        |
| 1M vectors   | ~$0          | ~$70/month        |
| 10M vectors  | ~$5–10/month | $300–500+/month   |

Examples of managed vector databases:

* Pinecone
* Weaviate Cloud
* Qdrant Cloud

Managed services provide:

* Automatic scaling
* High availability
* Multi-region deployment
* Infrastructure management

However, they introduce recurring subscription costs.

---

## Retrieval Performance

The implemented system achieved the following retrieval metrics:

| Metric          | Score   |
| --------------- | ------- |
| Recall@3        | 0.838   |
| Precision@3     | 0.249   |
| Hit Rate        | 0.838   |
| MRR@3           | 0.715   |
| nDCG@3          | 0.60    |
| Average Latency | 16.5 ms |
| P50 Latency     | 16.1 ms |
| P95 Latency     | 20.5 ms |

These results demonstrate that ChromaDB can provide strong retrieval quality while maintaining very low latency.

---

## When ChromaDB Is Suitable

ChromaDB is an effective choice when:

* Dataset size is below several million vectors
* Query volume is moderate
* Cost minimization is important
* Self-hosted deployment is acceptable

---

## When to Switch to a Managed Vector Database

A managed vector database becomes preferable when:

* High availability is required
* Multi-region deployments are necessary
* Vector count reaches tens of millions
* Query concurrency becomes very high
* Operational management overhead becomes significant

---

## Conclusion

For small-to-medium RAG deployments, ChromaDB provides a highly cost-effective alternative to managed vector databases. The system achieved strong retrieval performance (Recall@3 = 83.8%) while eliminating recurring vector database subscription costs.
