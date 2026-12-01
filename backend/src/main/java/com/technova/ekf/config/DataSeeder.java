package com.technova.ekf.config;

import com.technova.ekf.user.Role;
import com.technova.ekf.user.User;
import com.technova.ekf.user.UserRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.crypto.password.PasswordEncoder;

@Configuration
public class DataSeeder {
    private static final Logger log = LoggerFactory.getLogger(DataSeeder.class);

    @Bean
    CommandLineRunner seedUsers(UserRepository userRepository, PasswordEncoder passwordEncoder) {
        return args -> {
            seed(userRepository, passwordEncoder, "admin@technova.demo", "Admin@123", "Ava Admin", Role.ADMIN, "IT");
            seed(userRepository, passwordEncoder, "employee@technova.demo", "Employee@123", "Evan Employee", Role.EMPLOYEE, "Engineering");
            seed(userRepository, passwordEncoder, "hr@technova.demo", "Hr@12345", "Harper HR", Role.EMPLOYEE, "HR");
            log.info("Demo users seeded (synthetic TechNova Solutions data)");
        };
    }

    private void seed(UserRepository repo, PasswordEncoder encoder, String email, String password, String name, Role role, String dept) {
        if (repo.existsByEmail(email)) return;
        User u = new User();
        u.setEmail(email);
        u.setPasswordHash(encoder.encode(password));
        u.setFullName(name);
        u.setRole(role);
        u.setDepartment(dept);
        repo.save(u);
    }
}
