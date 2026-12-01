package com.technova.ekf.document;

import com.technova.ekf.integration.ai.AiServiceClient;
import com.technova.ekf.user.User;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.file.*;
import java.time.Instant;
import java.util.*;

@Service
public class DocumentService {
    private final DocumentRepository documentRepository;
    private final AiServiceClient aiServiceClient;
    private final Path storageRoot;

    public DocumentService(DocumentRepository documentRepository,
                           AiServiceClient aiServiceClient,
                           @Value("${app.storage.path}") String storagePath) throws IOException {
        this.documentRepository = documentRepository;
        this.aiServiceClient = aiServiceClient;
        this.storageRoot = Paths.get(storagePath).toAbsolutePath().normalize();
        Files.createDirectories(this.storageRoot);
    }

    public DocumentRecord upload(MultipartFile file, String department, String sourceType, String version,
                                 String accessRoles, String accessDepartments, User user) throws IOException {
        String original = Objects.requireNonNullElse(file.getOriginalFilename(), "upload.bin");
        String ext = "";
        int dot = original.lastIndexOf('.');
        if (dot >= 0) ext = original.substring(dot).toLowerCase();
        if (!List.of(".pdf", ".docx", ".txt", ".pptx", ".xlsx").contains(ext)) {
            throw new IllegalArgumentException("Unsupported file type. Allowed: PDF, DOCX, TXT, PPTX, XLSX");
        }

        UUID id = UUID.randomUUID();
        String safeName = id + ext;
        Path target = storageRoot.resolve(safeName);
        Files.copy(file.getInputStream(), target, StandardCopyOption.REPLACE_EXISTING);

        DocumentRecord rec = new DocumentRecord();
        rec.setId(id);
        rec.setName(original);
        rec.setOriginalFilename(original);
        rec.setFileType(ext.replace(".", "").toUpperCase());
        rec.setDepartment(department == null || department.isBlank() ? "General" : department);
        rec.setSourceType(sourceType == null || sourceType.isBlank() ? "document" : sourceType);
        rec.setVersion(version == null || version.isBlank() ? "1.0" : version);
        rec.setStoragePath(target.toString());
        rec.setUploadedBy(user.getEmail());
        rec.setAccessRoles(accessRoles == null || accessRoles.isBlank() ? "EMPLOYEE,ADMIN" : accessRoles);
        rec.setAccessDepartments(accessDepartments == null ? "" : accessDepartments);
        rec.setUploadedAt(Instant.now());
        rec.setStatus("UPLOADED");
        documentRepository.save(rec);

        // trigger ingestion
        try {
            Map<String, Object> payload = new HashMap<>();
            payload.put("document_id", rec.getId().toString());
            payload.put("file_path", rec.getStoragePath());
            payload.put("document_name", rec.getName());
            payload.put("department", rec.getDepartment());
            payload.put("source_type", rec.getSourceType());
            payload.put("version", rec.getVersion());
            payload.put("access_roles", Arrays.stream(rec.getAccessRoles().split(",")).map(String::trim).filter(s -> !s.isBlank()).toList());
            payload.put("access_departments", Arrays.stream(rec.getAccessDepartments().split(",")).map(String::trim).filter(s -> !s.isBlank()).toList());
            payload.put("uploaded_by", user.getEmail());
            Map<String, Object> resp = aiServiceClient.ingestDocument(payload);
            rec.setStatus(Objects.toString(resp.getOrDefault("status", "INDEXED")));
            Object cc = resp.get("chunks_indexed");
            if (cc instanceof Number n) rec.setChunkCount(n.intValue());
            rec.setLastError(null);
        } catch (Exception e) {
            rec.setStatus("FAILED");
            rec.setLastError(e.getClass().getSimpleName() + ": " + e.getMessage());
        }
        documentRepository.save(rec);
        return rec;
    }

    public List<DocumentRecord> listAll() {
        return documentRepository.findAllByOrderByUploadedAtDesc();
    }

    public DocumentRecord get(UUID id) {
        return documentRepository.findById(id).orElseThrow(() -> new NoSuchElementException("Document not found"));
    }

    public void delete(UUID id) {
        DocumentRecord rec = get(id);
        try { aiServiceClient.deleteDocument(id.toString()); } catch (Exception ignored) {}
        try { if (rec.getStoragePath() != null) Files.deleteIfExists(Paths.get(rec.getStoragePath())); } catch (Exception ignored) {}
        documentRepository.delete(rec);
    }

    public DocumentRecord reindex(UUID id) throws IOException {
        DocumentRecord rec = get(id);
        if (rec.getStoragePath() == null || !Files.exists(Paths.get(rec.getStoragePath()))) {
            throw new IOException("Stored file missing for document " + id);
        }
        try {
            Map<String, Object> payload = new HashMap<>();
            payload.put("document_id", rec.getId().toString());
            payload.put("file_path", rec.getStoragePath());
            payload.put("document_name", rec.getName());
            payload.put("department", rec.getDepartment());
            payload.put("source_type", rec.getSourceType());
            payload.put("version", rec.getVersion());
            payload.put("access_roles", Arrays.stream(rec.getAccessRoles().split(",")).map(String::trim).filter(s -> !s.isBlank()).toList());
            payload.put("access_departments", Arrays.stream(rec.getAccessDepartments().split(",")).map(String::trim).filter(s -> !s.isBlank()).toList());
            Map<String, Object> resp = aiServiceClient.ingestDocument(payload);
            rec.setStatus(Objects.toString(resp.getOrDefault("status", "INDEXED")));
            Object cc = resp.get("chunks_indexed");
            if (cc instanceof Number n) rec.setChunkCount(n.intValue());
            rec.setLastError(null);
        } catch (Exception e) {
            rec.setStatus("FAILED");
            rec.setLastError(e.getClass().getSimpleName() + ": " + e.getMessage());
        }
        return documentRepository.save(rec);
    }
}
