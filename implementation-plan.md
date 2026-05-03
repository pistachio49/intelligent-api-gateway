Phase 1: Core Foundation (The Standard API Gateway)
Build a fully functioning standard gateway robust enough to impress without any AI features.

Spring Cloud Gateway: Set up fundamental routing configurations mapping paths to backend services.
Spring Security (OAuth 2.0): Add authentication layers to secure endpoints.
Rate Limiting: Implement a Redis-backed token bucket algorithm to protect backend services from abusive traffic.
Circuit Breaker: Add Resilience4J to prevent cascade failures when underlying services degrade.
Phase 2: Observability & Log Ingestion
Establish the data pipeline that makes the intelligent features possible.

Kafka Infrastructure: Spin up a Kafka broker alongside Zookeeper (or KRaft) using docker-compose.
Gateway Interceptors: Implement a 

RequestLoggingFilter
 that intercepts all traffic and extracts essential context (e.g., source IP, path, response status, latency).
Log Streaming: Build a 

RequestLogProducer
 that formats this context into a JSON event payload and publishes it asynchronously to the Kafka topic.
Observability: Expose basic metrics via Actuator to be scraped by Prometheus.
Phase 3: AI Anomaly Detection (Layer 2 - Option A)
Detect abnormal traffic patterns using an ML or statistical approach.

Streaming Consumer (Python): Create a Python service that consistently trails the Kafka topic.
ML Detection Logic: Implement algorithms (such as an evolving Z-score or Isolation Forest) to dynamically flag unusual request rates, latency spikes, or questionable IP patterns.
Metric Exposition: Export the detection metrics/results via Prometheus for visualization on a Grafana real-time dashboard.
Phase 4: LLM Log Analysis (Layer 2 - Option C)
Synthesize actionable insights from the unstructured traffic stream using Generative AI.

Secondary Consumer (Python): Create an independent Kafka consumer to process logs for semantic insights.
Prompt Engineering: Batch recent logs and inject them into a well-crafted system prompt.
LLM Integration: Pipe this data to Claude or OpenAI to generate concise, human-readable traffic summaries and incident reports (similar to what an SRE might write up).
Output Endpoints: Implement simple FastAPI endpoints to query the latest analysis.
Phase 5: Verification & End-to-End Testing
Ensure the real-world utility of the gateway through deliberate stress-testing.

Verification Plan
Automated Tests
Unit and Integration Tests: Ensure that Spring Cloud Gateway accurately forwards generic requests via WebTestClient.
Consumer Tests: Write pytest cases mapping mock traffic data directly into the Python detector class to guarantee edge-case anomaly detection works correctly.
Manual Verification
Traffic Generation: We will write simple Bash/Python scripts (or use tools like wrk) to repeatedly ping the gateway with "normal" traffic patterns.
Abuse Simulation: Follow up with rapid script-bursts simulating a DDoS or intensive scraping bot.
Observability Review:
Check Grafana manually to visually verify if the sudden traffic surge triggered an anomaly alert curve.
Examine the LLM Log Analyser GET /analysis/latest endpoint to parse its written summary of the simulated attack.
Resilience Check: Check Gateway logs to ensure Redis rate limiters successfully throttled repeated IPs automatically without crashing the Java process.
