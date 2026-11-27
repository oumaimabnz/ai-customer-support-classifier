# AI Customer Support Classifier

A local LLM-powered customer support classification API built with **Python, FastAPI, Ollama, and Docker**.

The application automatically classifies customer support messages into five predefined categories using a locally hosted language model. It includes structured output validation, automated tests, API health checks, and a reproducible evaluation workflow.

## Features

- **Local LLM inference:** Uses Ollama with `llama3.2:3b`, without requiring an external inference API.
- **REST API:** Exposes classification through FastAPI.
- **Structured output:** Returns machine-readable JSON classifications.
- **Input validation:** Uses Pydantic to validate incoming requests.
- **Error handling:** Handles model connectivity failures, timeouts, and upstream errors.
- **Health checks:** Provides liveness and readiness endpoints.
- **Containerization:** Supports Docker and Docker Compose.
- **Automated testing:** Includes 14 tests using pytest and mocked model responses.
- **Continuous integration:** GitHub Actions workflow for automated tests and linting.
- **Model evaluation:** Includes labeled datasets, prompt comparisons, and classification metrics.

## Technology Stack

| Category | Technologies |
|---|---|
| Language | Python 3.13 |
| API framework | FastAPI, Pydantic |
| LLM inference | Ollama, Llama 3.2 3B |
| HTTP client | HTTPX |
| Testing | pytest |
| Code quality | Ruff |
| Containerization | Docker, Docker Compose |
| CI | GitHub Actions |

## Architecture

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

The API communicates with a locally running Ollama server. When deployed through Docker Compose, the API runs inside a container while Ollama runs on the host machine.

## Classification Categories

| Category | Description |
|---|---|
| `billing` | Payments, invoices, charges, and subscriptions |
| `shipping` | Delivery, tracking, delays, and missing packages |
| `returns` | Returns, replacements, and exchanges |
| `product_question` | Product features, specifications, and compatibility |
| `other` | General inquiries and account-related questions |

Each message receives exactly one category.

## Getting Started

### Prerequisites

- Python 3.13
- Ollama installed locally
- Git
- Docker Desktop (optional)

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-customer-support-classifier.git
cd ai-customer-support-classifier
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Install the Ollama model

```bash
ollama pull llama3.2:3b
```

Ensure the Ollama service is running.

### 3. Create a virtual environment

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Copy `.env.example` to `.env`.

Example configuration:

```dotenv
OLLAMA_MODEL=llama3.2:3b
OLLAMA_BASE_URL=http://localhost:11434
```

### 6. Start the API

```bash
uvicorn app.api:app --reload
```

The API will be available at:

- API: http://localhost:8000
- Interactive documentation: http://localhost:8000/docs

## API Usage

### Classify a message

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

### Health checks

| Endpoint | Purpose |
|---|---|
| `GET /health/live` | Confirms the API process is responding |
| `GET /health/ready` | Checks Ollama connectivity and configured model availability |

The readiness endpoint returns HTTP 503 when the required model service is unavailable.

## Running with Docker

Build and start the API container:

```bash
docker compose up -d --build
```

Check its status:

```bash
docker compose ps
```

Stop the application:

```bash
docker compose down
```

The Docker Compose configuration uses `host.docker.internal` to connect the containerized API to Ollama running on the host.

Ollama must be running and accessible from the container.

## Testing

Run the automated test suite:

```bash
python -m pytest -v
```

The project currently contains **14 passing automated tests**, covering classification logic, input validation, API behavior, and error scenarios.

Model interactions are mocked, so these tests do not require a running Ollama server.

### Code quality

Run Ruff:

```bash
ruff check app tests evaluation
```

The project also includes a `pyproject.toml` file for tool configuration.

## Model Evaluation

The classifier was evaluated using synthetic, manually labeled customer support messages.

Two classification prompts were compared on a 50-message development dataset.

| Evaluation | Correct | Accuracy |
|---|---:|---:|
| Baseline prompt — development | 46/50 | 92% |
| Improved prompt — development | 49/50 | 98% |
| Improved prompt — held-out test | 24/25 | 96% |

The improved prompt includes more detailed category definitions and explicit rules for distinguishing billing, product questions, and general account inquiries.

### Run evaluation

Development dataset:

```bash
python -m evaluation.evaluate --dataset evaluation/dataset.csv --output evaluation/results.csv
```

Held-out test dataset:

```bash
python -m evaluation.evaluate --dataset evaluation/test.csv --output evaluation/results_test.csv
```

Analyze the saved results:

```bash
python -m evaluation.metrics
```

The evaluation workflow calculates classification accuracy and supports per-category precision, recall, F1-score, confusion-matrix inspection, and error analysis.

### Evaluation limitations

- The datasets are small and synthetic.
- The development dataset was used for prompt improvement.
- The held-out test dataset contains only 25 examples.
- LLM predictions can vary between runs and model versions.
- Results do not establish production accuracy on real customer messages.

## Continuous Integration

A GitHub Actions workflow is configured in `.github/workflows/ci.yml`.

On pushes and pull requests, the workflow is designed to:

1. Set up Python 3.13.
2. Install project dependencies.
3. Run Ruff static checks.
4. Execute the automated pytest suite.

The workflow does not require Ollama or Docker because model interactions are mocked.

## Future Improvements

- Expand evaluation with larger, more diverse datasets.
- Add confidence estimation and human-review handling for ambiguous messages.
- Introduce request logging and performance monitoring.
- Benchmark inference latency and throughput.
- Add integration tests for real Ollama inference.
- Evaluate alternative local models and classification strategies.

## Project Status

Functional prototype with automated testing, Docker support, and an evaluation workflow. Intended as a portfolio project demonstrating practical LLM integration and software engineering practices.