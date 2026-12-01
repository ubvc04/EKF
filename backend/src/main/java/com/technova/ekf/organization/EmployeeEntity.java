package com.technova.ekf.organization;

import jakarta.persistence.*;

@Entity @Table(name = "employees")
public class EmployeeEntity {
    @Id private String id;
    @Column(nullable=false) private String name;
    @Column(nullable=false, unique=true) private String email;
    private String department;
    private String role;
    private String manager;
    private String title;
    public String getId(){return id;} public void setId(String id){this.id=id;}
    public String getName(){return name;} public void setName(String name){this.name=name;}
    public String getEmail(){return email;} public void setEmail(String email){this.email=email;}
    public String getDepartment(){return department;} public void setDepartment(String department){this.department=department;}
    public String getRole(){return role;} public void setRole(String role){this.role=role;}
    public String getManager(){return manager;} public void setManager(String manager){this.manager=manager;}
    public String getTitle(){return title;} public void setTitle(String title){this.title=title;}
}
