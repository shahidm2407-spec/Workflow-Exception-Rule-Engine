from collections import Counter

class ReportGenerator:
    def __init__(self, records, violations):
        self.records = records
        self.violations = violations

    def generate_summary(self):
        total_records = len(self.records)
        total_violations = len(self.violations)

        severity_counter = Counter(v.severity for v in self.violations)
        rule_counter = Counter(v.rule_name for v in self.violations)

        most_common_rule = (
        rule_counter.most_common(1)[0][0]
        if rule_counter else "None"
    )
        
        summary = {
            "total_records": total_records,
            "total_violations": total_violations,
            "severity_breakdown": severity_counter,
            "most_common_rule": most_common_rule
        }

        return summary
    
    def print_summary(self):
        summary = self.generate_summary()

        print("\n===== PROCESSING SUMMARY =====")
        print(f"Total Records: {summary['total_records']}")
        print(f"Total Violations: {summary['total_violations']}\n")

        print("Severity Breakdown:")
        for severity, count in summary["severity_breakdown"].items():
            print(f"{severity}: {count}")

        print(f"\nMost Frequent Violation: {summary['most_common_rule']}")

    def export_to_file(self, filename="output/validation_report.txt"):
        summary = self.generate_summary()

        with open(filename, "w") as f:
            f.write("===== PROCESSING SUMMARY =====\n")
            f.write(f"Total Records: {summary['total_records']}\n")
            f.write(f"Total Violations: {summary['total_violations']}\n\n")

            f.write("Severity Breakdown:\n")
            for severity, count in summary["severity_breakdown"].items():
                f.write(f"{severity}: {count}\n")

            f.write(f"\nMost Frequent Violation: {summary['most_common_rule']}\n")