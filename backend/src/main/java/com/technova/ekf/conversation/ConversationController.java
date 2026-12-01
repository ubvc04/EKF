package com.technova.ekf.conversation;

import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/conversations")
public class ConversationController {
    private final ConversationRepository repo;
    public ConversationController(ConversationRepository repo) { this.repo = repo; }
    @GetMapping public List<ConversationEntity> list() { return repo.findAll(); }
    @GetMapping("/{id}") public ConversationEntity get(@PathVariable String id) { return repo.findById(id).orElseThrow(); }
}
