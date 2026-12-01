package com.technova.ekf.config;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.technova.ekf.organization.*;
import com.technova.ekf.conversation.*;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;
import java.util.Map;

@Configuration
public class SyntheticDataSeeder {
    private static final Logger log = LoggerFactory.getLogger(SyntheticDataSeeder.class);
    private final ObjectMapper mapper = new ObjectMapper();

    @Bean
    CommandLineRunner seedSyntheticData(DepartmentRepository deptRepo, EmployeeRepository empRepo,
                                        ProjectRepository projectRepo, TicketRepository ticketRepo,
                                        ConversationRepository convRepo) {
        return args -> {
            try {
                seedDepartments(deptRepo);
                seedEmployees(empRepo);
                seedProjects(projectRepo);
                seedTickets(ticketRepo);
                seedConversations(convRepo);
                log.info("Synthetic TechNova demo data seeded (labeled DEMONSTRATION DATA)");
            } catch (Exception e) {
                log.warn("Synthetic data seeding skipped/partial: {}", e.getMessage());
            }
        };
    }

    private void seedDepartments(DepartmentRepository repo) throws Exception {
        if (repo.count() > 0) return;
        List<Map<String, Object>> items = readList("organization/departments.json");
        for (Map<String, Object> m : items) {
            DepartmentEntity d = new DepartmentEntity();
            d.setId(s(m.get("id"))); d.setName(s(m.get("name"))); d.setHead(s(m.get("head")));
            d.setLocation(s(m.get("location")));
            Object resp = m.get("responsibilities");
            d.setResponsibilities(resp instanceof List<?> l ? String.join("; ", l.stream().map(String::valueOf).toList()) : s(resp));
            repo.save(d);
        }
        log.info("Seeded {} departments", items.size());
    }

    private void seedEmployees(EmployeeRepository repo) throws Exception {
        if (repo.count() > 0) return;
        List<Map<String, Object>> items = readList("organization/employees.json");
        for (Map<String, Object> m : items) {
            EmployeeEntity e = new EmployeeEntity();
            e.setId(s(m.get("id"))); e.setName(s(m.get("name"))); e.setEmail(s(m.get("email")));
            e.setDepartment(s(m.get("department"))); e.setRole(s(m.get("role")));
            e.setManager(s(m.get("manager"))); e.setTitle(s(m.get("title")));
            repo.save(e);
        }
        log.info("Seeded {} employees", items.size());
    }

    private void seedProjects(ProjectRepository repo) throws Exception {
        if (repo.count() > 0) return;
        List<Map<String, Object>> items = readList("organization/projects.json");
        for (Map<String, Object> m : items) {
            ProjectEntity p = new ProjectEntity();
            p.setId(s(m.get("id"))); p.setName(s(m.get("name"))); p.setDepartment(s(m.get("department")));
            p.setOwner(s(m.get("owner"))); p.setTeamName(s(m.get("team"))); p.setStatus(s(m.get("status")));
            p.setDescription(s(m.get("description")));
            repo.save(p);
        }
        log.info("Seeded {} projects", items.size());
    }

    private void seedTickets(TicketRepository repo) throws Exception {
        if (repo.count() > 0) return;
        List<Map<String, Object>> items = readList("tickets/it_tickets.json");
        for (Map<String, Object> m : items) {
            TicketEntity t = new TicketEntity();
            t.setTicketId(s(m.get("ticket_id"))); t.setTitle(s(m.get("title"))); t.setRequesterEmail(s(m.get("requester_email")));
            t.setRequesterName(s(m.get("requester_name"))); t.setDepartment(s(m.get("department")));
            t.setAssignedTeam(s(m.get("assigned_team"))); t.setStatus(s(m.get("status")));
            t.setPriority(s(m.get("priority"))); t.setApplication(s(m.get("application")));
            t.setCreatedAt(s(m.get("created_at"))); t.setSummary(s(m.get("summary")));
            repo.save(t);
        }
        log.info("Seeded {} tickets", items.size());
    }

    private void seedConversations(ConversationRepository repo) throws Exception {
        if (repo.count() > 0) return;
        List<Map<String, Object>> items = readList("conversations/conversations.json");
        for (Map<String, Object> m : items) {
            ConversationEntity c = new ConversationEntity();
            c.setId(s(m.get("id"))); c.setTitle(s(m.get("title"))); c.setDepartment(s(m.get("department")));
            c.setSupportTeam(s(m.get("support_team")));
            Object participants = m.get("participants");
            c.setParticipants(participants instanceof List<?> l ? String.join(", ", l.stream().map(String::valueOf).toList()) : s(participants));
            c.setMessagesJson(mapper.writeValueAsString(m.get("messages")));
            Object actions = m.get("action_items");
            c.setActionItems(actions instanceof List<?> l ? String.join("; ", l.stream().map(String::valueOf).toList()) : s(actions));
            c.setSourceType("conversation");
            repo.save(c);
        }
        log.info("Seeded {} conversations", items.size());
    }

    private List<Map<String, Object>> readList(String relative) throws Exception {
        String[] candidates = {
                "sample-data/" + relative,
                "../sample-data/" + relative,
                "../../sample-data/" + relative,
                "/app/sample-data/" + relative
        };
        for (String c : candidates) {
            Path p = Path.of(c).normalize();
            if (Files.exists(p)) {
                try (InputStream is = Files.newInputStream(p)) {
                    return mapper.readValue(is, new TypeReference<List<Map<String, Object>>>() {});
                }
            }
        }
        // classpath fallback
        try (InputStream is = getClass().getClassLoader().getResourceAsStream("sample-data/" + relative)) {
            if (is != null) return mapper.readValue(is, new TypeReference<List<Map<String, Object>>>() {});
        }
        throw new IllegalStateException("Sample data not found: " + relative);
    }

    private String s(Object o) { return o == null ? null : String.valueOf(o); }
}
