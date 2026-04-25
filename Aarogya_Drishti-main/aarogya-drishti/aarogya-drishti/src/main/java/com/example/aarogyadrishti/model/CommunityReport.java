package com.example.aarogyadrishti.model;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import lombok.Data;
import java.time.LocalDate;

@Data
@Entity
public class CommunityReport {
    // Add this inside the public class CommunityReport { ... }

    public CommunityReport() {
        // This empty constructor is required by Hibernate
    }

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String disease;
    private String location; // e.g., "VillageX, DistrictY"
    private int caseCount;
    private LocalDate reportDate;

    public void setreportDate(LocalDate now) {
    }

    public void setLocation(String s) {
    }

    public void setCaseCount(int i) {
    }

    public void setDisease(String dengue) {
    }

    public void setReportDate(LocalDate now) {
    }
}