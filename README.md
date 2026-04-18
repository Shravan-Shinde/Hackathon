# CrisisLens

CrisisLens is a real-time financial crisis early warning platform. It aggregates disparate macroeconomic, market microstructure, and alternative data signals into a unified predictive dashboard. Using an ensemble machine learning architecture, CrisisLens identifies the structural precursors of banking instability, market crashes, and liquidity shortages before they cascade into systemic events.

By combining low-latency ingestion of over 40 distinct features with a robust 252D rolling correlation engine, CrisisLens transforms raw noise into actionable intelligence. Users can validate underlying signal drivers through SHAP-based model explainability, discover inverse-pair hedging opportunities, and dynamically interrogate market conditions using the integrated AI Analyst.

## Architecture

```mermaid
graph TD;
    A[Data Connectors: FRED, Yahoo, NewsAPI] --> B[FastAPI Ingestion Engine];
    B --> C[Redis Streams / Cache];
    C --> D[TimescaleDB];
    C --> E[XGBoost ML Ensemble];
    E --> F[Scoring / SHAP Explainer];
    F --> C;
    C --> G[WebSocket Server];
    G --> H[React / Vite Dashboard];
    I[LLM Agent] --> H;
```

## Local Setup

To deploy CrisisLens locally, follow these 10 distinct commands:

```bash
# 1. Clone the repository
git clone https://github.com/vedantjadhav21/JPCode-Team.git

# 2. Navigate into the project
cd JPCode-Team

# 3. Create the environment settings file
cp .env.example .env

# 4. Open and configure required API keys in .env
# (nano .env or use your preferred editor)

# 5. Build the Docker volumes and network
docker network create crisislens_net

# 6. Install the frontend dependencies
cd frontend && npm install

# 7. Start the backend infrastructure
cd .. && docker-compose build

# 8. Spin up PostgreSQL, Redis, and FastAPI services
docker-compose up -d

# 9. Verify the backend health endpoint
curl http://localhost:8000/healthz

# 10. Start the React development frontend
cd frontend && npm run dev
```

## Environment Variables

| Variable | Description | Example / Default |
| -------- | ----------- | ----------------- |
| `FRED_API_KEY` | Federal Reserve Economic Data API key | `abcdef1234567890` |
| `NEWSAPI_KEY` | Key for realtime global news sentiment | `your_newsapi_key` |
| `DATABASE_URL` | TimescaleDB connection string | `postgresql+asyncpg://usr:pwd@db:5432/cl` |
| `REDIS_URL` | Redis cache and Pub/Sub connection | `redis://redis:6379/0` |
| `OPENAI_API_KEY` | For the CrisisLens AI Analyst agent | `sk-...` |

## API Reference

CrisisLens provides a comprehensive REST API for model interrogation and signal querying.

**Health Check**
```bash
curl -X GET http://localhost:8000/healthz
```

**Get Live Opportunities: Defensive Assets**
```bash
curl -X GET "http://localhost:8000/v1/opportunities/defensive?crisis_type=BANKING_INSTABILITY&limit=5"
```

**Get Live Opportunities: Inverse Pairs**
```bash
curl -X GET "http://localhost:8000/v1/opportunities/inverse?limit=5"
```

**Get Backtest Validation Report**
```bash
curl -X GET http://localhost:8000/v1/backtest/report
```

**Historical Sentiment Scores**
```bash
curl -X GET "http://localhost:8000/v1/sentiment/history?days=7"
```

## Model Methodology
CrisisLens utilizes an ensemble approach centered around XGBoost. XGBoost handles the non-linear relationship topologies typical of financial crisis environments—such as the interactions between sovereign yields, corporate credit spreads, and instantaneous volatility (VIX). The models are trained on robustly labelled historical structural events from 2000-2025.
Inference outputs leverage **SHAP (SHapley Additive exPlanations)**. As predictions are generated, SHAP calculates the marginal contribution of all 42 variables against the base scenario, ensuring that every crisis alert clearly broadcasts its underlying reasoning to the user via Waterfall expansions, avoiding black-box assertions.

## Limitations & Known Gaps 
- **Microstructure Limitations:** Flash crashes and localized latency arbitrage events bypass the detection window as our models depend on hourly/daily macro aggregates.
- **Novel Regulatory Shifts:** Regulatory interventions (e.g. abrupt changes in Dodd-Frank provisions or Basel requirements) cause structural breaks that historically degrade model recall transiently.
- **Synthetic Data Overlays:** For demonstration in specific crisis simulation modes, synthetic paths substitute real-time data due to strict vendor API limits.
