import csv
from models import Record
from rule_engine import RuleEngine
from report import ReportGenerator

def load_records(file_path):
    records = []

    with open(file_path, newline="") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            record = Record(
                row["id"],
                row["timestamp"],
                row["value"],
                row["category"]
            )
            records.append(record)

    return records

def validate_records(records):
    engine = RuleEngine()
    all_violations = []

    for record in records:
        violations = engine.validate(record)
        all_violations.extend(violations)

    return all_violations

def main():
    file_path = "data/records.csv"

    # 1. Load data
    records = load_records(file_path)

    # 2. Validate
    violations = validate_records(records)

    # 3. Generate report
    report = ReportGenerator(records, violations)

    report.print_summary()
    report.export_to_file()


if __name__ == "__main__":
    main()