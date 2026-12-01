package com.technova.ekf.admin;

import com.technova.ekf.audit.AuditLog;
import com.technova.ekf.audit.AuditLogRepository;
import com.technova.ekf.chat.ChatHistoryRepository;
import com.technova.ekf.document.DocumentRepository;
import com.technova.ekf.user.UserRepository;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/admin")
public class AdminController {
    private final UserRepository userRepository;
    private final DocumentRepository documentRepository;
    private final ChatHistoryRepository chatHistoryRepository;
    private final AuditLogRepository auditLogRepository;

    public AdminController(UserRepository userRepository, DocumentRepository documentRepository, ChatHistoryRepository chatHistoryRepository, AuditLogRepository auditLogRepository) {
        this.userRepository = userRepository; this.documentRepository = documentRepository;
        this.chatHistoryRepository = chatHistoryRepository; this.auditLogRepository = auditLogRepository;
    }

    @GetMapping("/stats")
    public Map<String, Object> stats() {
        return Map.of(
                "users", userRepository.count(),
                "documents", documentRepository.count(),
                "searches", chatHistoryRepository.count(),
                "auditLogs", auditLogRepository.count()
        );
    }

    @GetMapping("/audit")
    public java.util.List<AuditLog> audit() { return auditLogRepository.findTop100ByOrderByCreatedAtDesc(); }
}
