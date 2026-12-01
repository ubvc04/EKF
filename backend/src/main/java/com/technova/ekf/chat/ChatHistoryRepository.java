package com.technova.ekf.chat;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.UUID;

public interface ChatHistoryRepository extends JpaRepository<ChatHistory, UUID> {
    List<ChatHistory> findTop50ByUserIdOrderByCreatedAtDesc(String userId);
    List<ChatHistory> findTop100ByOrderByCreatedAtDesc();
}
