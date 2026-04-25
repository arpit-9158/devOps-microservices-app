package com.example.aarogyadrishti.repository;

import com.example.aarogyadrishti.model.Patient;
import org.springframework.data.jpa.repository.JpaRepository;

public interface PatientRepository extends JpaRepository<Patient, String> {
}