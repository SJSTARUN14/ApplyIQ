package com.applyiq.backend;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

@SpringBootApplication
@RestController
public class ApplyIqBackendApplication {

    public static void main(String[] args) {
        SpringApplication.run(ApplyIqBackendApplication.class, args);
    }

    @GetMapping("/")
    public String home() {
        return "ApplyIQ Spring Boot Backend is running!";
    }
}
