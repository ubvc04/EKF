package com.technova.ekf.integration.ai;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestClient;

import java.util.Map;

@Component
public class AiServiceClient {
    private final RestClient restClient;
    private final String internalToken;

    public AiServiceClient(@Value("${app.ai-service.base-url}") String baseUrl,
                           @Value("${app.ai-service.internal-token}") String internalToken) {
        this.restClient = RestClient.builder().baseUrl(baseUrl).build();
        this.internalToken = internalToken;
    }

    public Map<String, Object> query(Map<String, Object> payload) {
        return restClient.post()
                .uri("/api/query")
                .contentType(MediaType.APPLICATION_JSON)
                .header("X-Internal-Token", internalToken)
                .body(payload)
                .retrieve()
                .body(Map.class);
    }

    public Map<String, Object> ingestDocument(Map<String, Object> payload) {
        return restClient.post()
                .uri("/api/ingest/document")
                .contentType(MediaType.APPLICATION_JSON)
                .header("X-Internal-Token", internalToken)
                .body(payload)
                .retrieve()
                .body(Map.class);
    }

    public Map<String, Object> deleteDocument(String documentId) {
        return restClient.delete()
                .uri("/api/ingest/document/{id}", documentId)
                .header("X-Internal-Token", internalToken)
                .retrieve()
                .body(Map.class);
    }

    public Map<String, Object> health() {
        return restClient.get().uri("/api/health").retrieve().body(Map.class);
    }
}
