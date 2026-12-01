package com.technova.ekf.auth;

import com.technova.ekf.auth.dto.AuthDtos.*;
import com.technova.ekf.user.Role;
import com.technova.ekf.user.User;
import com.technova.ekf.user.UserRepository;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.security.core.Authentication;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

import java.util.Map;

@RestController
@RequestMapping("/api/auth")
public class AuthController {
    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;
    private final JwtService jwtService;

    public AuthController(UserRepository userRepository, PasswordEncoder passwordEncoder, JwtService jwtService) {
        this.userRepository = userRepository;
        this.passwordEncoder = passwordEncoder;
        this.jwtService = jwtService;
    }

    @PostMapping("/login")
    public AuthResponse login(@Valid @RequestBody LoginRequest req) {
        User user = userRepository.findByEmail(req.email().toLowerCase().trim())
                .orElseThrow(() -> new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Invalid credentials"));
        if (!user.isActive() || !passwordEncoder.matches(req.password(), user.getPasswordHash())) {
            throw new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Invalid credentials");
        }
        String token = jwtService.generateToken(user.getEmail(), Map.of(
                "role", user.getRole().name(),
                "uid", user.getId().toString(),
                "department", user.getDepartment() == null ? "" : user.getDepartment()
        ));
        return toAuthResponse(user, token);
    }

    @PostMapping("/register")
    @ResponseStatus(HttpStatus.CREATED)
    public AuthResponse register(@Valid @RequestBody RegisterRequest req) {
        String email = req.email().toLowerCase().trim();
        if (userRepository.existsByEmail(email)) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "Email already registered");
        }
        User user = new User();
        user.setEmail(email);
        user.setPasswordHash(passwordEncoder.encode(req.password()));
        user.setFullName(req.fullName().trim());
        user.setDepartment(req.department());
        user.setRole(Role.EMPLOYEE); // self-register is employee only
        userRepository.save(user);
        String token = jwtService.generateToken(user.getEmail(), Map.of(
                "role", user.getRole().name(),
                "uid", user.getId().toString(),
                "department", user.getDepartment() == null ? "" : user.getDepartment()
        ));
        return toAuthResponse(user, token);
    }

    @GetMapping("/me")
    public MeResponse me(Authentication authentication) {
        User user = (User) authentication.getPrincipal();
        return new MeResponse(user.getId().toString(), user.getEmail(), user.getFullName(), user.getRole().name(), user.getDepartment());
    }

    private AuthResponse toAuthResponse(User user, String token) {
        return new AuthResponse(token, user.getEmail(), user.getFullName(), user.getRole().name(), user.getDepartment(), user.getId().toString());
    }
}
