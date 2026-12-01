package com.technova.ekf.chat;

import com.technova.ekf.integration.ai.AiServiceClient;
import com.technova.ekf.user.User;
import com.technova.ekf.audit.AuditService;
import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;

import java.time.Instant;
import java.util.*;

@RestController
@RequestMapping("/api/chat")
public class ChatController {
    private final AiServiceClient aiServiceClient;
    private final ChatHistoryRepository chatHistoryRepository;
    private final AuditService auditService;

    public ChatController(AiServiceClient aiServiceClient, ChatHistoryRepository chatHistoryRepository, AuditService auditService) {
        this.aiServiceClient = aiServiceClient;
        this.chatHistoryRepository = chatHistoryRepository;
        this.auditService = auditService;
    }

    public record ChatRequest(@NotBlank String query, String conversationId, List<Map<String, Object>> history) {}
    public record ChatMessageDto(String role, String content) {}

    @PostMapping("/query")
    public Map<String, Object> query(@Valid @RequestBody ChatRequest req, Authentication auth) {
        User user = (User) auth.getPrincipal();
        Map<String, Object> payload = new HashMap<>();
        payload.put("query", req.query());
        payload.put("conversation_id", req.conversationId());
        payload.put("history", req.history() == null ? List.of() : req.history());
        payload.put("user", Map.of(
                "user_id", user.getId().toString(),
                "email", user.getEmail(),
                "role", user.getRole().name(),
                "department", user.getDepartment() == null ? "" : user.getDepartment(),
                "permissions", List.of()
        ));
        payload.put("top_k", 8);
        payload.put("include_conversations", true);
        payload.put("include_documents", true);
        payload.put("include_mcp", true);

        Map<String, Object> response;
        try {
            response = aiServiceClient.query(payload);
        } catch (Exception e) {
            response = new HashMap<>();
            response.put("answer", "AI service is unavailable. Please ensure ai-service is running. Error: " + e.getClass().getSimpleName());
            response.put("citations", List.of());
            response.put("sources_used", List.of());
            response.put("recommendations", List.of());
            response.put("insufficient_evidence", true);
            response.put("conflicts", List.of());
            response.put("synthetic_data_notice", "DEMONSTRATION DATA - TechNova Solutions (synthetic)");
        }

        // save history
        ChatHistory h = new ChatHistory();
        h.setUserId(user.getId().toString());
        h.setUserEmail(user.getEmail());
        h.setQuery(req.query());
        h.setAnswer(Objects.toString(response.get("answer"), ""));
        h.setCreatedAt(Instant.now());
        h.setSourcesUsed(Objects.toString(response.get("sources_used"), "[]"));
        chatHistoryRepository.save(h);
        try { auditService.log(user, "CHAT_QUERY", "CHAT", h.getId().toString(), "query=" + req.query()); } catch (Exception ignored) {}

        return response;
    }

    @GetMapping("/history")
    public List<ChatHistory> history(Authentication auth) {
        User user = (User) auth.getPrincipal();
        return chatHistoryRepository.findTop50ByUserIdOrderByCreatedAtDesc(user.getId().toString());
    }
}
