package com.technova.ekf.organization;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
public interface DepartmentRepository extends JpaRepository<DepartmentEntity, String> { Optional<DepartmentEntity> findByNameIgnoreCase(String name); }
