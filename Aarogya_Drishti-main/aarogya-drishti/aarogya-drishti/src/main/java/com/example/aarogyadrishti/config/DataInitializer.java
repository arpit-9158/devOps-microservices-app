package com.example.aarogyadrishti.config;

import com.example.aarogyadrishti.model.CommunityReport;
import com.example.aarogyadrishti.model.Patient;
import com.example.aarogyadrishti.repository.CommunityReportRepository;
import com.example.aarogyadrishti.repository.PatientRepository;
import org.springframework.beans.factory.annotation.Autowired; // Make sure this is imported
import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.time.LocalDate;

@Configuration
public class DataInitializer {

    // 1. Add fields for the repositories
    private final PatientRepository patientRepository;
    private final CommunityReportRepository reportRepository;

    // 2. Add a constructor for Spring to inject the repositories
    @Autowired
    public DataInitializer(PatientRepository patientRepository, CommunityReportRepository reportRepository) {
        this.patientRepository = patientRepository;
        this.reportRepository = reportRepository;
    }

    // 3. The CommandLineRunner bean now uses the fields from the class
    @Bean
    public CommandLineRunner initDatabase() {
        return args -> {
            System.out.println("Preloading mock data...");

            // Create a mock patient
            Patient patient1 = new Patient();
            patient1.setPatientId("PAT7890");
            patient1.setName("Ramesh Kumar");
            patient1.setMedicalHistory("Patient has a history of Type 2 Diabetes diagnosed in 2015. " +
                    "Underwent an appendectomy in 2018. Allergic to penicillin. " +
                    "Currently on Metformin 500mg daily. Complained of fever and cough on last visit on 2024-08-15.");
            patientRepository.save(patient1);

            // Create some mock community reports for hotspots
            CommunityReport report1 = new CommunityReport();
            report1.setDisease("Dengue");
            report1.setLocation("Sector 14, Rewari");
            report1.setCaseCount(8);
            report1.setReportDate(LocalDate.now());
            reportRepository.save(report1);

            CommunityReport report2 = new CommunityReport();
            report2.setDisease("Typhoid");
            report2.setLocation("Model Town, Rewari");
            report2.setCaseCount(3);
            report2.setReportDate(LocalDate.now());
            reportRepository.save(report2);

            CommunityReport report3 = new CommunityReport();
            report3.setDisease("Dengue");
            report3.setLocation("Sector 14, Rewari"); // Same location as report1 to create a hotspot
            report3.setCaseCount(4);
            report3.setReportDate(LocalDate.now());
            reportRepository.save(report3);

            System.out.println("Mock data preloaded successfully.");
        };
    }
}