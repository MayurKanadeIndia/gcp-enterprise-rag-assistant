# Verification log — 30 November 2026

Environment: Ubuntu 24.04 WSL2, Docker-hosted Ollama. Results transcribed from the developer's terminal screenshots.

## Model inventory

| Model | ID | Reported size |
|---|---|---|
| qwen2.5:1.5b | 65ec06548149 | 986 MB |
| all-minilm:22m | 1b226e2802db | 45 MB |

## Automated tests

Command: `python3 -m unittest discover -s tests -v`

All six tests passed in 0.012 seconds: blank question, generation receives context, identical vectors, document loading, orthogonal vectors, retrieval ranking. Model calls are mocked where applicable.

## Live model-backed functional evaluation

| Question | Retrieved documents and scores | Actual answer | Result |
|---|---|---|---|
| Who must approve production deployments? | deployment-policy.txt: 0.7013; access-policy.txt: 0.4016 | The application owner and the platform security team must approve production deployments. | Pass |
| How frequently is privileged access reviewed? | access-policy.txt: 0.5188; incident-response.txt: 0.1470 | Privileged access is reviewed every 90 days. | Pass |
| What is the office cafeteria menu? | access-policy.txt: 0.1067; incident-response.txt: 0.1044 | I could not find this information in the provided documents. | Pass |

These are three manually assessed examples using fictional policy documents. Cosine similarities are not confidence probabilities. Retrieved filenames are candidate references, not verified citations. The observed abstention is not proof of robust hallucination prevention. No retrieval threshold has been calibrated, and there is no broad accuracy, performance, security or production-readiness evaluation.

Cloud services and production controls remain planned.
