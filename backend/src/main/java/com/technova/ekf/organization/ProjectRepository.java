package com.technova.ekf.organization;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
public interface ProjectRepository extends JpaRepository<ProjectEntity, String> { List<ProjectEntity> findByNameContainingIgnoreCase(String name); }
