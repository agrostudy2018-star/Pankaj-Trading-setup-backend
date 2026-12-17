
# PANKAJ TRADING APP - Backend

Python FastAPI backend for market analysis and trading signals.

## Current Features
- API health check
- Backend status
- Market data health status
- Swagger API documentation

## API Endpoints
- `/` - Backend information
- `/api/health` - Health check
- `/api/data-health` - Market data status
- `/docs` - API documentation

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start server:

```bash
uvicorn main:app --reload
```

Open:

http://127.0.0.1:8000/docs

## Important
No live market data is connected yet.
No real BUY CE/PE signals are generated yet.
