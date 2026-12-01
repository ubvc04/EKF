package com.technova.ekf.auth.dto;

import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;

public class AuthDtos {
    public record LoginRequest(@Email @NotBlank String email, @NotBlank String password) {}
    public record RegisterRequest(@Email @NotBlank String email, @NotBlank String password, @NotBlank String fullName, String department) {}
    public record AuthResponse(String token, String email, String fullName, String role, String department, String userId) {}
    public record MeResponse(String userId, String email, String fullName, String role, String department) {}
}
