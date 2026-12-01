package com.technova.ekf.document;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.UUID;

public interface DocumentRepository extends JpaRepository<DocumentRecord, UUID> {
    List<DocumentRecord> findAllByOrderByUploadedAtDesc();
}
