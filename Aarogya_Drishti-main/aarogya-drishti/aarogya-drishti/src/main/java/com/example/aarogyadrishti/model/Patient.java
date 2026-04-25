package com.example.aarogyadrishti.model;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.Lob;

import lombok.Data;

@Data

public class Patient {
    // Add this inside the public class Patient { ... }

    public Patient() {
        // This empty constructor is required by Hibernate
    }
    @Id
    private String patientId;

    private String name;

    @Lob
    private String medicalHistory;

    public void setPatientId(String pat7890) {
    }

    public void setName(String rameshKumar) {
    }

    public void setMedicalHistory(String s) {
    }



}
