#!/bin/bash
# Create Kafka topics for the gateway
# Run this after Kafka is up: docker compose exec kafka bash /scripts/topics.sh

KAFKA_BOOTSTRAP=localhost:9092

echo "Creating Kafka topics..."

kafka-topics --create \
  --bootstrap-server $KAFKA_BOOTSTRAP \
  --topic gateway-request-logs \
  --partitions 3 \
  --replication-factor 1 \
  --if-not-exists

kafka-topics --create \
  --bootstrap-server $KAFKA_BOOTSTRAP \
  --topic gateway-anomaly-alerts \
  --partitions 1 \
  --replication-factor 1 \
  --if-not-exists

echo "Topics created:"
kafka-topics --list --bootstrap-server $KAFKA_BOOTSTRAP
