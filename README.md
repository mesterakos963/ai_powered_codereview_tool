# AI Code Review Assistant

AI-powered FastAPI backend for structured Android, Kotlin, and Jetpack Compose code reviews.

The service accepts submitted code, retrieves relevant local best-practice notes, asks OpenAI for a structured review, validates the response with guardrails, and returns typed review findings.

## Features

- FastAPI backend with OpenAPI docs
- `POST /review/code` endpoint for Kotlin/Android code review
- Pydantic request and response models
- OpenAI structured output integration
- Local markdown knowledge base for lightweight RAG
- Prompt safety rules for cautious code review behavior
- Response guardrails for generated review results
- Unit and API tests with pytest
- Docker and Docker Compose setup

## Requirements

- Python 3.12
- OpenAI API key
- Docker, optional

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the backend with development dependencies:

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

Create a local environment file:

```bash
cp .env.example .env
```

Edit `.env` and set your OpenAI API key:

```env
APP_NAME="AI Code Review Assistant"
APP_VERSION="0.1.0"
OPENAI_API_KEY="your-api-key"
OPENAI_MODEL="gpt-4.1-mini"
```

The `.env` file is ignored by Git.

## Run Locally

```bash
uvicorn app.main:app --reload
```

Open the API docs:

```text
http://127.0.0.1:8000/docs
```

Health check:

```bash
curl http://127.0.0.1:8000/health
```

Code review:

```bash
curl -X POST "http://127.0.0.1:8000/review/code" \
  -H "Content-Type: application/json" \
  -d @examples/review_code_request.json
```

More examples are available in [examples/api_usage.md](examples/api_usage.md).

## Run With Docker

Build and run the API:

```bash
docker compose up --build
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## Tests

Run the full test suite:

```bash
pytest
```

Run lint checks:

```bash
ruff check .
```

## API Overview

### `GET /health`

Returns a simple health status:

```json
{"status":"ok"}
```

### `POST /review/code`

Request:

```json
{
  "code": "fun Greeting() {}",
  "context": "Optional feature description"
}
```

Response:

```json
{
  "summary": "Short review summary.",
  "overall_score": 85,
  "findings": [
    {
      "category": "compose",
      "severity": "low",
      "line_reference": "Line 2",
      "problem": "Description of the issue.",
      "suggestion": "Concrete improvement suggestion.",
      "example_fix": "Optional code example.",
      "confidence": 0.8
    }
  ]
}
```

## Knowledge Base

The local knowledge base lives in [knowledge_base](knowledge_base). It contains small markdown notes for:

- Android architecture
- Jetpack Compose
- Kotlin coroutines
- Accessibility
- Testing

The review flow retrieves relevant chunks from these documents and includes them as context for the model.

## MVP Scope

This backend MVP focuses on pasted code review through a FastAPI endpoint. It does not yet include:

- GitHub pull request integration
- Inline PR comments
- Authentication
- Review history
- Observability dashboards
- Vector database storage
