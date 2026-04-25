package com.example.aarogyadrishti;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.autoconfigure.domain.EntityScan; // <-- Add this import
import org.springframework.data.jpa.repository.config.EnableJpaRepositories;

@EnableJpaRepositories("com.example.aarogyadrishti.repository")
@EntityScan("com.example.aarogyadrishti.model") // <-- Add this line
@SpringBootApplication
public class AarogyaDrishtiApplication {

	public static void main(String[] args) {
		SpringApplication.run(AarogyaDrishtiApplication.class, args);
	}

}