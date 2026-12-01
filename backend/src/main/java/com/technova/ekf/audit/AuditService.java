package com.technova.ekf.audit;

import com.technova.ekf.user.User;
import org.springframework.stereotype.Service;

@Service
public class AuditService {
    private final AuditLogRepository repo;
    public AuditService(AuditLogRepository repo) { this.repo = repo; }

    public void log(User user, String action, String resourceType, String resourceId, String details) {
        AuditLog a = new AuditLog();
        if (user != null) { a.setActorEmail(user.getEmail()); a.setActorRole(user.getRole().name()); }
        a.setAction(action); a.setResourceType(resourceType); a.setResourceId(resourceId); a.setDetails(details);
        repo.save(a);
    }
}
