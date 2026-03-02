🚀 Data Validation & Rule Engine System

📌 Overview

A configurable rule-based validation engine built in Python that processes structured CSV records, applies configurable validation rules, detects violations, and generates analytical reports.
This project demonstrates modular architecture, rule abstraction, aggregation logic, and reporting automation.

🏗 Architecture

Data → Record Model → Rule Engine → Violations → Reporting Layer → Export

Components:

models.py → Record and Violation data models
config.py → Centralized configurable rule definitions
rule_engine.py → Applies validation rules dynamically
report.py → Aggregates and summarizes violations
main.py → Orchestrates workflow execution


⚙ Features

Config-driven validation logic
Severity categorization (Warning / Major / Critical)
Duplicate detection
Threshold-based validation
Aggregated violation reporting
Summary export to text file


📊 Sample Output

===== PROCESSING SUMMARY =====
Total Records: 25
Total Violations: 16

Severity Breakdown:
Warning: 6
Critical: 6
Major: 4

Most Frequent Violation: Warning Value Threshold
▶ How to Run
cd src
python main.py


🧠 Concepts Demonstrated

Object-Oriented Design
Separation of Concerns
Configuration-Driven Systems
Data Aggregation with Collections
File Handling & Automation