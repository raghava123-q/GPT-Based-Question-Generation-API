# Question Generation API

> **Task B5** — Enterprise-grade AI-powered interview question generation microservice  
> Part of the AI Voice Interview System

---

## 🏗️ System Architecture

```
Client Request
      │
      ▼
┌─────────────────────────────────┐
│         FastAPI Gateway         │
│  ┌───────────────────────────┐  │
│  │   Rate Limiter (slowapi)  │  │
│  │   Request Size Limit      │  │
│  │   CORS Middleware         │  │
│  └───────────────────────────┘  │
│              │                  │
│  ┌───────────▼───────────────┐  │
│  │   Request Validation      │  │
│  │   (Pydantic + Validators) │  │
│  └───────────────────────────┘  │
│              │                  │
│  ┌───────────▼───────────────┐  │
│  │   QuestionGeneratorService│  │
│  │   ┌─────────────────────┐ │  │
│  │   │ QuestionPromptBuilder│ │  │
│  │   └─────────────────────┘ │  │
│  │   ┌─────────────────────┐ │  │
│  │   │ GeminiProvider      │ │  │
│  │   │  • Async calls      │ │  │
│  │   │  • Retry + Backoff  │ │  │
│  │   │  • Timeout handling │ │  │
│  │   └─────────────────────┘ │  │
│  │   ┌─────────────────────┐ │  │
│  │   │ Fallback Templates  │ │  │
│  │   │ (48 curated Qs)     │ │  │
│  │   └─────────────────────┘ │  │
│  └───────────────────────────┘  │
└─────────────────────────────────┘
      │
      ▼
   JSON Response
```

---

## 📁 Folder Structure

```
Task 5/
├── app/
│   ├── __init__.py
│   ├── main.py                          # FastAPI app factory + middleware
│   ├── api/
│   │   ├── __init__.py
│   │   └── question_routes.py           # POST /api/v1/questions/generate
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py                    # Pydantic BaseSettings
│   │   ├── exceptions.py               # Custom exceptions + handlers
│   │   └── logging.py                  # Structured JSON logging
│   ├── prompts/
│   │   ├── __init__.py
│   │   └── question_prompt_builder.py   # LLM prompt engineering
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── question_schema.py           # Pydantic models + enums
│   ├── services/
│   │   ├── __init__.py
│   │   └── question_generator_service.py # Gemini provider + orchestrator
│   └── validators/
│       ├── __init__.py
│       └── domain_validator.py          # Input sanitization + validation
├── tests/
│   ├── __init__.py
│   ├── conftest.py                      # Shared fixtures
│   ├── test_prompt_builder.py           # Prompt construction tests
│   ├── test_question_generator_service.py # Service layer tests
│   ├── test_question_routes.py          # Integration tests
│   └── test_validators.py              # Validation tests
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── README.md
└── requirements.txt
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- pip
- (Optional) Google Gemini API key

### 1. Clone & Setup

```bash
cd "Task 5"

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy example config
cp .env.example .env

# Edit .env and add your Gemini API key (optional)
# Without a key, the service runs in fallback-only mode
```

### 3. Run the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Access the API

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

## 📡 API Reference

### `POST /api/v1/questions/generate`

Generate an AI-powered interview question.

**Request Body:**
```json
{
  "domain": "Java",
  "difficulty": "Medium"
}
```

| Field        | Type   | Required | Default  | Description                      |
|-------------|--------|----------|----------|----------------------------------|
| `domain`    | string | ✅ Yes   | —        | One of 16 supported domains      |
| `difficulty`| string | ❌ No    | "Medium" | Easy, Medium, or Hard           |

**Supported Domains:**

| Domain | Domain | Domain | Domain |
|--------|--------|--------|--------|
| Java | Python | JavaScript | React |
| Node.js | Spring Boot | Database | SQL |
| Machine Learning | Deep Learning | DevOps | System Design |
| Operating Systems | Computer Networks | Data Structures | Algorithms |

**Success Response (200):**
```json
{
  "success": true,
  "question": "Explain JVM architecture and the role of each component.",
  "domain": "Java",
  "difficulty": "Medium",
  "generated_at": "2026-01-01T12:00:00Z"
}
```

**Validation Error (400):**
```json
{
  "success": false,
  "error": "Unsupported domain: 'Rust'. Please provide a valid domain.",
  "error_code": "INVALID_DOMAIN"
}
```

**Rate Limit Exceeded (429):**
```json
{
  "success": false,
  "error": "Rate limit exceeded.",
  "error_code": "RATE_LIMIT_EXCEEDED"
}
```

---

## 🧪 Running Tests

```bash
# Run all tests
pytest tests/ -v

# Run with coverage report
pytest tests/ -v --cov=app --cov-report=term-missing

# Run specific test files
pytest tests/test_validators.py -v
pytest tests/test_prompt_builder.py -v
pytest tests/test_question_generator_service.py -v
pytest tests/test_question_routes.py -v
```

---

## 🐳 Docker Deployment

### Build and Run

```bash
# Build the image
docker build -t question-generation-api .

# Run the container
docker run -p 8000:8000 --env-file .env question-generation-api
```

### Using Docker Compose

```bash
docker-compose up -d
```

---

## 🔒 Security Features

| Feature | Implementation |
|---------|---------------|
| Input Sanitization | HTML tag stripping, special char removal, length limits |
| Rate Limiting | 30 req/min per IP via slowapi |
| Request Size Limits | 1 MB maximum request body |
| API Key Protection | Keys loaded from env vars, never logged |
| Structured Logging | JSON logs with correlation IDs, no sensitive data |
| CORS | Configurable origins (restrict in production) |

---

## ⚡ Performance

| Metric | Target |
|--------|--------|
| Response Time | < 3 seconds |
| Async Endpoints | ✅ All endpoints are async |
| Non-blocking LLM calls | ✅ Gemini calls run in thread pool |
| Fallback Latency | < 50ms (template questions) |
| Concurrent Support | ✅ Thread-safe service layer |

---

## 🔄 API Flow Diagram

```
[Client]
   │
   │  POST /api/v1/questions/generate
   │  {"domain": "Java", "difficulty": "Medium"}
   │
   ▼
[Rate Limiter] ──── Exceeded? ──→ 429 Response
   │
   │  Pass
   ▼
[Pydantic Validation] ──── Invalid? ──→ 422 Response
   │
   │  Valid
   ▼
[Domain Validator] ──── Unsupported? ──→ 400 Response
   │
   │  Valid
   ▼
[Prompt Builder] ──→ Build structured prompt
   │
   ▼
[Gemini Provider] ──→ Call AI with retry
   │
   ├── Success ──→ Parse response ──→ 200 Response
   │
   └── Failure ──→ [Fallback Templates] ──→ 200 Response
```

---

## ✅ Acceptance Criteria

| # | Criteria | Status |
|---|---------|--------|
| 1 | FastAPI POST endpoint at `/api/v1/questions/generate` | ✅ |
| 2 | Request validation (domain required, non-empty, valid domain) | ✅ |
| 3 | Difficulty support (Easy, Medium, Hard) with default | ✅ |
| 4 | AI question generation service layer | ✅ |
| 5 | Prompt engineering per domain × difficulty | ✅ |
| 6 | Structured response schema with timestamp | ✅ |
| 7 | All 10 edge cases handled | ✅ |
| 8 | Production-grade architecture (layered) | ✅ |
| 9 | Pydantic models with validation + enums | ✅ |
| 10 | Gemini LLM integration with retry + fallback | ✅ |
| 11 | Unit tests + integration tests + edge case tests | ✅ |
| 12 | Input sanitization + rate limiting + security | ✅ |
| 13 | Structured logging | ✅ |
| 14 | Docker deployment support | ✅ |
| 15 | Async endpoints + non-blocking calls | ✅ |
| 16 | 16 supported domains | ✅ |
