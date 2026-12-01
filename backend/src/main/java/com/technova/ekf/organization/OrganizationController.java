package com.technova.ekf.organization;

import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/org")
public class OrganizationController {
    private final DepartmentRepository deptRepo;
    private final EmployeeRepository empRepo;
    private final ProjectRepository projectRepo;
    private final TicketRepository ticketRepo;

    public OrganizationController(DepartmentRepository deptRepo, EmployeeRepository empRepo, ProjectRepository projectRepo, TicketRepository ticketRepo) {
        this.deptRepo = deptRepo; this.empRepo = empRepo; this.projectRepo = projectRepo; this.ticketRepo = ticketRepo;
    }

    @GetMapping("/departments") public List<DepartmentEntity> departments() { return deptRepo.findAll(); }
    @GetMapping("/departments/{name}") public DepartmentEntity department(@PathVariable String name) { return deptRepo.findByNameIgnoreCase(name).orElseThrow(); }
    @GetMapping("/employees") public List<EmployeeEntity> employees() { return empRepo.findAll(); }
    @GetMapping("/employees/by-email") public EmployeeEntity employeeByEmail(@RequestParam String email) { return empRepo.findByEmailIgnoreCase(email).orElseThrow(); }
    @GetMapping("/projects") public List<ProjectEntity> projects() { return projectRepo.findAll(); }
    @GetMapping("/projects/search") public List<ProjectEntity> projectSearch(@RequestParam String q) { return projectRepo.findByNameContainingIgnoreCase(q); }
    @GetMapping("/tickets") public List<TicketEntity> tickets() { return ticketRepo.findAll(); }
    @GetMapping("/tickets/{id}") public TicketEntity ticket(@PathVariable String id) { return ticketRepo.findById(id).orElseThrow(); }
    @GetMapping("/tickets/by-email") public List<TicketEntity> ticketsByEmail(@RequestParam String email) { return ticketRepo.findByRequesterEmailIgnoreCase(email); }
}
