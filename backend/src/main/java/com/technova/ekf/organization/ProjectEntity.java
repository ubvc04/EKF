package com.technova.ekf.organization;

import jakarta.persistence.*;

@Entity @Table(name = "projects")
public class ProjectEntity {
    @Id private String id;
    @Column(nullable=false) private String name;
    private String department;
    private String owner;
    private String teamName;
    private String status;
    @Column(length=4000) private String description;
    public String getId(){return id;} public void setId(String id){this.id=id;}
    public String getName(){return name;} public void setName(String name){this.name=name;}
    public String getDepartment(){return department;} public void setDepartment(String department){this.department=department;}
    public String getOwner(){return owner;} public void setOwner(String owner){this.owner=owner;}
    public String getTeamName(){return teamName;} public void setTeamName(String teamName){this.teamName=teamName;}
    public String getStatus(){return status;} public void setStatus(String status){this.status=status;}
    public String getDescription(){return description;} public void setDescription(String description){this.description=description;}
}
