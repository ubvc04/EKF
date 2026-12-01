package com.technova.ekf.audit;

import jakarta.persistence.*;
import java.time.Instant;
import java.util.UUID;

@Entity @Table(name = "audit_logs")
public class AuditLog {
    @Id @GeneratedValue(strategy = GenerationType.UUID) private UUID id;
    @Column(nullable=false) private Instant createdAt = Instant.now();
    private String actorEmail;
    private String actorRole;
    @Column(nullable=false) private String action;
    @Column(length=4000) private String details;
    private String resourceType;
    private String resourceId;
    public UUID getId(){return id;} public void setId(UUID id){this.id=id;}
    public Instant getCreatedAt(){return createdAt;} public void setCreatedAt(Instant createdAt){this.createdAt=createdAt;}
    public String getActorEmail(){return actorEmail;} public void setActorEmail(String actorEmail){this.actorEmail=actorEmail;}
    public String getActorRole(){return actorRole;} public void setActorRole(String actorRole){this.actorRole=actorRole;}
    public String getAction(){return action;} public void setAction(String action){this.action=action;}
    public String getDetails(){return details;} public void setDetails(String details){this.details=details;}
    public String getResourceType(){return resourceType;} public void setResourceType(String resourceType){this.resourceType=resourceType;}
    public String getResourceId(){return resourceId;} public void setResourceId(String resourceId){this.resourceId=resourceId;}
}
