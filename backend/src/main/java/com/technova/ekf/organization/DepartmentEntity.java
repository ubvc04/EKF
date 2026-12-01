package com.technova.ekf.organization;

import jakarta.persistence.*;

@Entity @Table(name = "departments")
public class DepartmentEntity {
    @Id private String id;
    @Column(nullable=false, unique=true) private String name;
    private String head;
    private String location;
    @Column(length=2000) private String responsibilities;
    public String getId(){return id;} public void setId(String id){this.id=id;}
    public String getName(){return name;} public void setName(String name){this.name=name;}
    public String getHead(){return head;} public void setHead(String head){this.head=head;}
    public String getLocation(){return location;} public void setLocation(String location){this.location=location;}
    public String getResponsibilities(){return responsibilities;} public void setResponsibilities(String responsibilities){this.responsibilities=responsibilities;}
}
