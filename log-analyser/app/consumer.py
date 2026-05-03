import logging

logger = logging.getLogger(__name__)

class RequestLogConsumer:
    def __init__(self, on_message_callback):
        self.on_message = on_message_callback
        
    def start(self):
        """Start consuming messages in a background thread."""
        pass

    def stop(self):
        """Stop the consumer gracefully."""
        pass
