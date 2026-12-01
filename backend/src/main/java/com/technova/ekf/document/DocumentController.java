package com.technova.ekf.document;

import com.technova.ekf.user.User;
import com.technova.ekf.audit.AuditService;
import org.springframework.http.HttpStatus;
import org.springframework.security.access.prepost.PreAuthorize;
import org.springframework.security.core.Authentication;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/documents")
public class DocumentController {
    private final DocumentService documentService;
    private final AuditService auditService;

    public DocumentController(DocumentService documentService, AuditService auditService) {
        this.documentService = documentService;
        this.auditService = auditService;
    }

    @GetMapping
    public List<DocumentRecord> list() {
        return documentService.listAll();
    }

    @GetMapping("/{id}")
    public DocumentRecord get(@PathVariable UUID id) {
        return documentService.get(id);
    }

    @PostMapping("/upload")
    @PreAuthorize("hasRole('ADMIN')")
    public DocumentRecord upload(@RequestParam("file") MultipartFile file,
                                 @RequestParam(defaultValue = "General") String department,
                                 @RequestParam(defaultValue = "document") String sourceType,
                                 @RequestParam(defaultValue = "1.0") String version,
                                 @RequestParam(defaultValue = "EMPLOYEE,ADMIN") String accessRoles,
                                 @RequestParam(defaultValue = "") String accessDepartments,
                                 Authentication auth) throws IOException {
        User user = (User) auth.getPrincipal();
        DocumentRecord rec = documentService.upload(file, department, sourceType, version, accessRoles, accessDepartments, user);
        try { auditService.log(user, "DOCUMENT_UPLOAD", "DOCUMENT", rec.getId().toString(), rec.getName()); } catch (Exception ignored) {}
        return rec;
    }

    @DeleteMapping("/{id}")
    @PreAuthorize("hasRole('ADMIN')")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void delete(@PathVariable UUID id, Authentication auth) {
        documentService.delete(id);
        try { User user = (User) auth.getPrincipal(); auditService.log(user, "DOCUMENT_DELETE", "DOCUMENT", id.toString(), "deleted"); } catch (Exception ignored) {}
    }

    @PostMapping("/{id}/reindex")
    @PreAuthorize("hasRole('ADMIN')")
    public DocumentRecord reindex(@PathVariable UUID id) throws IOException {
        return documentService.reindex(id);
    }
}
