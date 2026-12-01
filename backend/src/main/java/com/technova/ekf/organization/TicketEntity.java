package com.technova.ekf.organization;

import jakarta.persistence.*;

@Entity @Table(name = "tickets")
public class TicketEntity {
    @Id private String ticketId;
    private String title;
    private String requesterEmail;
    private String requesterName;
    private String department;
    private String assignedTeam;
    private String status;
    private String priority;
    private String application;
    private String createdAt;
    @Column(length=4000) private String summary;
    public String getTicketId(){return ticketId;} public void setTicketId(String ticketId){this.ticketId=ticketId;}
    public String getTitle(){return title;} public void setTitle(String title){this.title=title;}
    public String getRequesterEmail(){return requesterEmail;} public void setRequesterEmail(String requesterEmail){this.requesterEmail=requesterEmail;}
    public String getRequesterName(){return requesterName;} public void setRequesterName(String requesterName){this.requesterName=requesterName;}
    public String getDepartment(){return department;} public void setDepartment(String department){this.department=department;}
    public String getAssignedTeam(){return assignedTeam;} public void setAssignedTeam(String assignedTeam){this.assignedTeam=assignedTeam;}
    public String getStatus(){return status;} public void setStatus(String status){this.status=status;}
    public String getPriority(){return priority;} public void setPriority(String priority){this.priority=priority;}
    public String getApplication(){return application;} public void setApplication(String application){this.application=application;}
    public String getCreatedAt(){return createdAt;} public void setCreatedAt(String createdAt){this.createdAt=createdAt;}
    public String getSummary(){return summary;} public void setSummary(String summary){this.summary=summary;}
}
