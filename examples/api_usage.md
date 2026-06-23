# API Usage Examples

## Start the API locally

```bash
uvicorn app.main:app --reload
```

The API is available at:

```text
http://127.0.0.1:8000
```

Interactive docs:

```text
http://127.0.0.1:8000/docs
```

## Health check

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{"status":"ok"}
```

## Code review

```bash
curl -X POST "http://127.0.0.1:8000/review/code" \
  -H "Content-Type: application/json" \
  -d @examples/review_code_request.json
```

The response is a structured review result:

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

## Missing API key

If `OPENAI_API_KEY` is not configured, the review endpoint returns:

```json
{
  "detail": "OpenAI API key is not configured."
}
```
