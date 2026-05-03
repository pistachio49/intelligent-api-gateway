package com.gateway.service;

import org.springframework.stereotype.Service;
import com.gateway.model.RequestLogEvent;

@Service
public class RequestLogProducer {

    public void sendEvent(RequestLogEvent event) {
        // Implement Kafka producer logic here
    }
}
