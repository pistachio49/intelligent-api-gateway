# 🛡️ Intelligent API Gateway

An AI-powered API gateway that doesn't just route and throttle — it **understands** the traffic flowing through it.

## Architecture

```
Incoming Requests
       ↓
┌──────────────────────────────┐
│  Spring Cloud Gateway        │
│  ├─ OAuth 2.0 Authentication │
│  ├─ Rate Limiting (Redis)    │
│  ├─ Circuit Breaker          │
│  └─ Request Logging → Kafka  │
└──────────────────────────────┘
               ↓
         ┌─────────┐
         │  Kafka   │
         └─────────┘
          ↓       ↓
    ┌─────────┐ ┌──────────────┐
    │ Anomaly │ │ LLM Log      │
    │Detector │ │ Analyser     │
    │(sklearn)│ │(Claude/GPT)  │
    └─────────┘ └──────────────┘
          ↓       ↓
    ┌───────────────────┐
    │ Prometheus +      │
    │ Grafana Dashboard │
    └───────────────────┘
```

## Tech Stack

| Layer | Technology |
|---|---|
| API Gateway | Spring Boot 3.3, Spring Cloud Gateway |
| Authentication | OAuth 2.0 / JWT (Spring Security) |
| Rate Limiting | Redis 7 (Token Bucket + Sliding Window) |
| Resilience | Resilience4j (Circuit Breaker) |
| Event Streaming | Apache Kafka |
| Anomaly Detection | Python, FastAPI, scikit-learn |
| Log Analysis | Python, FastAPI, Claude/OpenAI API |
| Observability | Prometheus + Grafana |
| Containerisation | Docker Compose |

## Quick Start

### Prerequisites

- Java 21 (JDK)
- Maven 3.9+
- Python 3.12+
- Docker Desktop

### 1. Clone and configure

```bash
git clone https://github.com/YOUR_USERNAME/intelligent-api-gateway.git
cd intelligent-api-gateway
cp .env.example .env
# Edit .env with your LLM API key
```

### 2. Start infrastructure

```bash
docker compose up -d
```

### 3. Start the gateway

```bash
cd gateway
mvn spring-boot:run
```

### 4. Start Python services

```bash
# Terminal 1 — Anomaly Detector
cd anomaly-detector
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --port 8001 --reload

# Terminal 2 — Log Analyser
cd log-analyser
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --port 8002 --reload
```

### 5. Access dashboards

| Service | URL |
|---|---|
| Gateway | http://localhost:8080 |
| Gateway Health | http://localhost:8080/actuator/health |
| Anomaly Detector | http://localhost:8001/docs |
| Log Analyser | http://localhost:8002/docs |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 (admin/admin) |

## Project Structure

```
intelligent-api-gateway/
├── gateway/                 # Spring Boot API Gateway
├── anomaly-detector/        # Python ML anomaly detection service
├── log-analyser/            # Python LLM log analysis service
├── infra/                   # Infrastructure configs (Prometheus, Grafana, Kafka)
├── load-tests/              # k6 performance tests
├── docs/                    # Architecture docs and schemas
└── docker-compose.yml       # Infrastructure services
```

## Environment Variables

| Variable | Description | Default |
|---|---|---|
| `LLM_PROVIDER` | `ANTHROPIC` or `OPENAI` | `ANTHROPIC` |
| `ANTHROPIC_API_KEY` | Claude API key | — |
| `OPENAI_API_KEY` | OpenAI API key | — |
| `KAFKA_BOOTSTRAP_SERVERS` | Kafka broker address | `localhost:9092` |
| `REDIS_HOST` | Redis host | `localhost` |
| `REDIS_PORT` | Redis port | `6379` |

## License

MIT
