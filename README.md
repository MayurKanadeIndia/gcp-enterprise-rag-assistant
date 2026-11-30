# Enterprise RAG Knowledge Assistant — Local Foundation

Independent learning lab for building a document-grounded question-answering application, with a planned Google Cloud architecture. This is not a production or banking system. All supplied policies are fictional.

## Current implementation

Python CLI, text loading, local embedding requests, cosine-similarity retrieval, prompt construction, local LLM generation and six automated tests. Local model-backed execution was verified on Ubuntu WSL2 on 30 November 2026: all six automated tests and three manually evaluated questions passed. Google Cloud integration remains planned. See [verification](docs/verification.md) and [roadmap](ROADMAP.md).

```mermaid
flowchart LR
    D[Sample text files] --> E[Embedding model]
    Q[User question] --> E
    E --> V[In-memory vector ranking]
    V --> P[Retrieved text and question]
    P --> L[Local LLM]
    L --> A[Generated answer]
```

## Setup (Ubuntu WSL2)

Requires Python 3.10+, Docker and available disk/memory for the Ollama image and models. No Python packages are required.

```bash
docker run -d --name rag-ollama -p 127.0.0.1:11434:11434 -v rag-ollama-models:/root/.ollama ollama/ollama
docker exec rag-ollama ollama pull all-minilm:22m
docker exec rag-ollama ollama pull qwen2.5:1.5b
docker exec rag-ollama ollama list
```

If the container already exists, start it with `docker start rag-ollama` instead of recreating it. Check the active Docker context before starting.

## Run and verify

```bash
python3 -m unittest discover -s tests -v
python3 app.py --retrieve-only "Who must approve production deployments?"
python3 app.py "Who must approve production deployments?"
python3 app.py "How frequently is privileged access reviewed?"
python3 app.py "What is the office cafeteria menu?"
```

Expected policy answers: application owner and platform security team; every 90 days; cafeteria information is absent (the model should abstain, but this is not guaranteed). Retrieval scores are cosine similarities, not calibrated confidence. Displayed references are retrieved candidates, not verified citations. The automated tests mock model calls and do not establish real model quality.

## Verified local results

| Question | Top retrieved document | Cosine similarity | Outcome |
|---|---|---:|---|
| Who must approve production deployments? | deployment-policy.txt | 0.7013 | Correct: application owner and platform security team |
| How frequently is privileged access reviewed? | access-policy.txt | 0.5188 | Correct: every 90 days |
| What is the office cafeteria menu? | access-policy.txt | 0.1067 | Appropriate abstention |

Six automated tests passed in 0.012 seconds in the developer's local run. These are small-sample results, not a general accuracy benchmark. The application has no calibrated retrieval threshold; the observed abstention came from the generation workflow.

## Stop the runtime

```bash
docker stop rag-ollama
```

Restart using `docker start rag-ollama`. The named volume retains downloaded models. Do not commit model weights, credentials or private documents.

## Limitations and planned architecture

One short text file per chunk; embeddings recalculated per query; in-memory linear search; no authentication, persistent vector database, formal evaluation, production security or cloud deployment. Prompt instructions are not a security boundary. See [architecture](docs/architecture.md) for the proposed Vertex AI, AlloyDB and Cloud Run integration.

References: [Ollama Docker](https://docs.ollama.com/docker), [embedding API](https://docs.ollama.com/api/embed), [generation API](https://docs.ollama.com/api/generate).
