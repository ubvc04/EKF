package com.technova.ekf.document;

import jakarta.persistence.*;
import java.time.Instant;
import java.util.UUID;

@Entity
@Table(name = "documents")
public class DocumentRecord {
    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;
    @Column(nullable = false)
    private String name;
    private String originalFilename;
    private String fileType;
    private String department;
    private String sourceType = "document";
    private String version = "1.0";
    private String status = "UPLOADED"; // UPLOADED, INDEXED, FAILED
    private String storagePath;
    private String uploadedBy;
    @Column(length = 2000)
    private String accessRoles = "EMPLOYEE,ADMIN";
    @Column(length = 2000)
    private String accessDepartments = "";
    private Instant uploadedAt = Instant.now();
    private Integer chunkCount = 0;
    @Column(length = 4000)
    private String lastError;

    public UUID getId() { return id; }
    public void setId(UUID id) { this.id = id; }
    public String getName() { return name; }
    public void setName(String name) { this.name = name; }
    public String getOriginalFilename() { return originalFilename; }
    public void setOriginalFilename(String originalFilename) { this.originalFilename = originalFilename; }
    public String getFileType() { return fileType; }
    public void setFileType(String fileType) { this.fileType = fileType; }
    public String getDepartment() { return department; }
    public void setDepartment(String department) { this.department = department; }
    public String getSourceType() { return sourceType; }
    public void setSourceType(String sourceType) { this.sourceType = sourceType; }
    public String getVersion() { return version; }
    public void setVersion(String version) { this.version = version; }
    public String getStatus() { return status; }
    public void setStatus(String status) { this.status = status; }
    public String getStoragePath() { return storagePath; }
    public void setStoragePath(String storagePath) { this.storagePath = storagePath; }
    public String getUploadedBy() { return uploadedBy; }
    public void setUploadedBy(String uploadedBy) { this.uploadedBy = uploadedBy; }
    public String getAccessRoles() { return accessRoles; }
    public void setAccessRoles(String accessRoles) { this.accessRoles = accessRoles; }
    public String getAccessDepartments() { return accessDepartments; }
    public void setAccessDepartments(String accessDepartments) { this.accessDepartments = accessDepartments; }
    public Instant getUploadedAt() { return uploadedAt; }
    public void setUploadedAt(Instant uploadedAt) { this.uploadedAt = uploadedAt; }
    public Integer getChunkCount() { return chunkCount; }
    public void setChunkCount(Integer chunkCount) { this.chunkCount = chunkCount; }
    public String getLastError() { return lastError; }
    public void setLastError(String lastError) { this.lastError = lastError; }
}
