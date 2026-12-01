package com.technova.ekf.organization;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
public interface EmployeeRepository extends JpaRepository<EmployeeEntity, String> { Optional<EmployeeEntity> findByEmailIgnoreCase(String email); }
