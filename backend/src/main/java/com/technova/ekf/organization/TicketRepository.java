package com.technova.ekf.organization;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
public interface TicketRepository extends JpaRepository<TicketEntity, String> { List<TicketEntity> findByRequesterEmailIgnoreCase(String email); }
