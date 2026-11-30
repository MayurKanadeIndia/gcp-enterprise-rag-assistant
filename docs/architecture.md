# Architecture

## Local prototype

Python reads small text files, submits their contents and a user question to the same embedding model, ranks document vectors by cosine similarity, retrieves the top two and sends the selected text plus question to a local generation model. The two models run through Ollama in Docker, with the API published on host loopback only.

## Planned Google Cloud target (not implemented)

```mermaid
flowchart TD
    U[Authenticated user] --> C[Cloud Run API]
    D[Approved document ingestion] --> E[Vertex AI embeddings]
    E --> V[AlloyDB with pgvector]
    C --> E
    C --> V
    C --> G[Vertex AI generation]
    G --> C
    S[Secret Manager and IAM] -.-> C
    N[Private connectivity design] -.-> V
```

The exact Private Service Connect topology, identity permissions, data access rules and networking will be designed and validated before deployment. No Google Cloud resources are created by this local prototype.
