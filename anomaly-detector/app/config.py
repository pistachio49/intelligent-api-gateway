from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Anomaly detector configuration — loaded from environment variables."""

    # Kafka
    kafka_bootstrap_servers: str = "localhost:9092"
    kafka_topic_request_logs: str = "gateway-request-logs"
    kafka_consumer_group: str = "anomaly-detector-group"

    # Anomaly Detection
    anomaly_detection_window_size: int = 100  # Rolling window for stats
    anomaly_zscore_threshold: float = 3.0     # Z-score threshold for anomaly
    anomaly_check_interval_seconds: int = 10  # How often to run detection

    # Service
    service_host: str = "0.0.0.0"
    service_port: int = 8001

    # Gateway callback (to trigger rate limiting)
    gateway_base_url: str = "http://localhost:8080"

    class Config:
        env_file = "../../.env"
        env_file_encoding = "utf-8"


settings = Settings()
