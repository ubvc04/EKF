package com.technova.ekf.conversation;

import jakarta.persistence.*;

@Entity @Table(name = "conversations")
public class ConversationEntity {
    @Id private String id;
    private String title;
    private String department;
    private String supportTeam;
    @Column(length=2000) private String participants;
    @Column(length=8000) private String messagesJson;
    @Column(length=2000) private String actionItems;
    private String sourceType = "conversation";
    public String getId(){return id;} public void setId(String id){this.id=id;}
    public String getTitle(){return title;} public void setTitle(String title){this.title=title;}
    public String getDepartment(){return department;} public void setDepartment(String department){this.department=department;}
    public String getSupportTeam(){return supportTeam;} public void setSupportTeam(String supportTeam){this.supportTeam=supportTeam;}
    public String getParticipants(){return participants;} public void setParticipants(String participants){this.participants=participants;}
    public String getMessagesJson(){return messagesJson;} public void setMessagesJson(String messagesJson){this.messagesJson=messagesJson;}
    public String getActionItems(){return actionItems;} public void setActionItems(String actionItems){this.actionItems=actionItems;}
    public String getSourceType(){return sourceType;} public void setSourceType(String sourceType){this.sourceType=sourceType;}
}
