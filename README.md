# AI Customer Support Classifier

**Local LLM-powered customer support classification API built with Python, FastAPI, Ollama, and Docker.**

A backend application that automatically categorizes customer support messages using a locally hosted language model.

The project demonstrates practical LLM integration, structured output validation, REST API development, automated testing, containerization, continuous integration, and model evaluation.

[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688)](https://fastapi.tiangolo.com/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED)](https://www.docker.com/)
[![CI](https://github.com/YOUR_USERNAME/ai-customer-support-classifier/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR_USERNAME/ai-customer-support-classifier/actions/workflows/ci.yml)

## Key Features

- **Local LLM inference:** Uses Ollama and `llama3.2:3b` without relying on an external inference API.
- **REST API:** FastAPI endpoint for classifying customer messages.
- **Structured output:** JSON-based classification with predefined categories.
- **Input validation:** Pydantic request validation.
- **Error handling:** Handles model connection failures, timeouts, and upstream errors.
- **Health monitoring:** Separate liveness and readiness endpoints.
- **Containerization:** Docker and Docker Compose support.
- **Automated testing:** 14 unit/API tests and one real-model integration test.
- **Continuous integration:** GitHub Actions executes unit/API tests and Ruff checks.
- **Model evaluation:** Reproducible datasets, prompt comparisons, and classification metrics.

## Technology Stack

| Component | Technologies |
|---|---|
| Programming language | Python 3.13 |
| Backend | FastAPI, Pydantic |
| LLM | Ollama, Llama 3.2 3B |
| HTTP | HTTPX |
| Testing | pytest, unittest.mock |
| Code quality | Ruff |
| Containerization | Docker, Docker Compose |
| CI/CD | GitHub Actions |
| Evaluation | Python, labeled CSV datasets |

## System Architecture

```text
             Customer Support Message
                        |
                        v
                 FastAPI REST API
                   POST /classify
                        |
                        v
                Pydantic Validation
                        |
                        v
               Classification Logic
                        |
                        v
                   Ollama Client
                        |
                        v
                Local Llama 3.2 3B
                        |
                        v
                Category Validation
                        |
                        v
                   JSON Response
```

The application communicates with a locally running Ollama server.

When using Docker Compose, the FastAPI application runs inside a container and communicates with Ollama running on the host machine.

## Classification Categories

| Category | Description |
|---|---|
| `billing` | Payments, invoices, charges, and subscriptions |
| `shipping` | Delivery, tracking, delays, and missing packages |
| `returns` | Returns, replacements, and exchanges |
| `product_question` | Product features, specifications, and compatibility |
| `other` | General inquiries and account-related questions |

Each request produces one classification category.

## Getting Started

### Prerequisites

- Python 3.13
- Ollama
- Git
- Docker Desktop (optional)

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-customer-support-classifier.git
cd ai-customer-support-classifier
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Download the language model

```bash
ollama pull llama3.2:3b
```

Make sure the Ollama service is running.

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Copy `.env.example` to `.env`.

Example:

```dotenv
OLLAMA_MODEL=llama3.2:3b
OLLAMA_BASE_URL=http://localhost:11434
```

### 6. Start the API

```bash
uvicorn app.api:app --reload
```

The application will be available at:

- API: http://localhost:8000
- Interactive API documentation: http://localhost:8000/docs

## API Usage

### Classify a customer message

**Endpoint:** `POST /classify`

Example request:

```json
{
  "message": "Why was my subscription renewed automatically?"
}
```

Example response:

```json
{
  "category": "billing"
}
```

### Health Checks

| Endpoint | Description |
|---|---|
| `GET /` | Basic API endpoint |
| `GET /health/live` | Confirms the API process is responding |
| `GET /health/ready` | Checks Ollama connectivity and model availability |

The readiness endpoint returns HTTP 503 when the required model service is unavailable.

## Running with Docker

Build and start the application:

```bash
docker compose up -d --build
```

Check container status:

```bash
docker compose ps
```

Stop the application:

```bash
docker compose down
```

Docker Compose uses `host.docker.internal` to connect the containerized API to Ollama running on the host.

Ollama must be running and accessible from the container.

## Testing Strategy

The project separates automated unit/API tests from real-model integration testing.

### Unit and API Tests

Run:

```bash
python -m pytest -v
```

**14 tests** cover:

- API responses and request validation
- Classification response parsing
- Category validation
- Ollama connection failures
- Model response errors and timeouts
- Liveness and readiness endpoints

External model interactions are mocked, allowing the tests to run without an Ollama server.

### Real Ollama Integration Test

Run:

```bash
python -m pytest -v -m integration
```

This test calls the actual Ollama model and verifies that the application receives a valid classification.

Ollama and `llama3.2:3b` must be available locally.

### Run All Tests

With Ollama running:

```bash
python -m pytest -v -m ""
```

**Current test coverage by test count:** 15 tests, consisting of 14 unit/API tests and one real-model integration test.

### Code Quality

Run Ruff:

```bash
ruff check app tests evaluation
```

Tool configuration is maintained in `pyproject.toml`.

## Model Evaluation

The classifier was evaluated using small, synthetic, manually labeled customer support datasets.

Two prompts were compared on a 50-message development dataset. The improved prompt was subsequently evaluated on a separate 25-message test dataset.

### Evaluation Results

| Evaluation | Correct | Accuracy |
|---|---:|---:|
| Baseline prompt — development | 46/50 | 92% |
| Improved prompt — development | 49/50 | 98% |
| Improved prompt — held-out test | 24/25 | 96% |

The improved prompt provides more detailed category definitions and explicit rules for ambiguous cases.

### Reproduce Evaluation

Run the development evaluation:

```bash
python -m evaluation.evaluate --dataset evaluation/dataset.csv --output evaluation/results.csv
```

Run the held-out evaluation:

```bash
python -m evaluation.evaluate --dataset evaluation/test.csv --output evaluation/results_test.csv
```

Analyze saved predictions:

```bash
python -m evaluation.metrics
```

The evaluation workflow supports accuracy, per-category precision, recall, F1-score, confusion-matrix inspection, and error analysis.

### Evaluation Limitations

- Datasets are small and synthetic.
- The development dataset informed prompt improvements.
- The held-out test set contains only 25 examples.
- Model predictions may vary between runs.
- The results do not establish accuracy on real-world customer support traffic.

The evaluation results should be interpreted as preliminary experimental findings.

## Continuous Integration

GitHub Actions is configured through:

`.github/workflows/ci.yml`

On pushes and pull requests, the workflow:

1. Sets up Python 3.13.
2. Installs project dependencies.
3. Runs Ruff static checks.
4. Executes unit and API tests.

The real-model integration test is excluded from the default CI workflow because it requires a running Ollama server.

**CI status:** The latest workflow passed at the time of this README update.

## Future Improvements

- Expand evaluation with larger, more diverse datasets.
- Introduce confidence estimation and human-review handling for ambiguous requests.
- Add structured request logging and monitoring.
- Benchmark inference latency and throughput.
- Evaluate alternative local models and prompt strategies.
- Extend automated integration testing to a dedicated model-enabled environment.

## Project Status

**Functional prototype — tested and containerized.**

The project demonstrates an end-to-end local LLM classification workflow with API development, structured validation, error handling, automated testing, Docker support, continuous integration, and reproducible evaluation.

It is intended as an AI engineering portfolio project rather than a production-deployed customer support service.