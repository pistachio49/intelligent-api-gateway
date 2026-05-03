from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Log analyser configuration — loaded from environment variables."""

    # LLM Provider: "ANTHROPIC" or "OPENAI"
    llm_provider: str = "ANTHROPIC"
    anthropic_api_key: str = ""
    openai_api_key: str = ""

    # LLM Model
    anthropic_model: str = "claude-sonnet-4-20250514"
    openai_model: str = "gpt-4o"

    # Kafka
    kafka_bootstrap_servers: str = "localhost:9092"
    kafka_topic_request_logs: str = "gateway-request-logs"
    kafka_consumer_group: str = "log-analyser-group"

    # Log aggregation
    log_batch_size: int = 50            # Number of events per analysis batch
    log_batch_timeout_seconds: int = 60  # Max wait time before analysing a batch

    # Service
    service_host: str = "0.0.0.0"
    service_port: int = 8002

    class Config:
        env_file = "../../.env"
        env_file_encoding = "utf-8"


settings = Settings()
