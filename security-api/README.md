# security-api

Backend API for the API Key Authentication Anti-Pattern exercise. Demonstrates how a static `x-api-key` header check works, and why it is considered a weak authentication mechanism.

## Endpoints

| Method | Endpoint    | API Key Required | Description             |
| ------ | ----------- | ----------------- | ------------------------ |
| GET    | `/health`   | No                 | Health check              |
| GET    | `/api/data` | Yes                | Returns static JSON       |
| POST   | `/api/data` | Yes                | Returns confirmation      |

## Requirements

- Python 3.9+
- pip

## Installation

```bash
git clone https://github.com/<your-username>/security-api.git
cd security-api
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Running the server

```bash
python app.py
```

The API will be available at `http://localhost:5000`.

## API Key

The demo API key is hardcoded in `app.py`:

```
sk-course-demo-12345
```

Send it in every protected request using the `x-api-key` header.

## Manual tests

### 1. Health

```bash
curl -i http://localhost:5000/health
```

Expected: `200 OK`

### 2. GET without API key

```bash
curl -i http://localhost:5000/api/data
```

Expected: `401 Unauthorized`

### 3. GET with incorrect API key

```bash
curl -i http://localhost:5000/api/data -H "x-api-key: wrong-key"
```

Expected: `401 Unauthorized`

### 4. GET with correct API key

```bash
curl -i http://localhost:5000/api/data -H "x-api-key: sk-course-demo-12345"
```

Expected: `200 OK` with the protected JSON.

### 5. POST without API key

```bash
curl -i -X POST http://localhost:5000/api/data
```

Expected: `401 Unauthorized`

### 6. POST with correct API key

```bash
curl -i -X POST http://localhost:5000/api/data -H "x-api-key: sk-course-demo-12345"
```

Expected: `200 OK` with `{"message": "POST received"}`.

## Why this is an anti-pattern

The API key is static, shared, and sent directly by the client on every request. It never expires, is not scoped to a specific user, and is easy to leak (browser dev tools, network logs, source code). Real-world APIs should use mechanisms such as OAuth2, signed short-lived tokens (JWT), or per-user credentials with proper rotation and revocation instead of a single static secret.
