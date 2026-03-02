from datetime import datetime

class Record:
    def __init__(self, record_id, timestamp, value, category):
        self.record_id = int(record_id)

        if timestamp:
            self.timestamp = datetime.strptime(timestamp, '%Y-%m-%d %H:%M:%S')
        else:
            self.timestamp = None

        self.value = float(value)
        self.category = category

    def __repr__(self):
        return f'Record_id = {self.record_id}, value = {self.value}'

class Violation:
    def __init__(self, record_id, rule_name, severity, message):
        self.record_id = record_id
        self.rule_name = rule_name
        self.severity = severity
        self.message = message

    def __repr__(self):
        return (
            f"Violation("
            f"record_id={self.record_id}, "
            f"rule='{self.rule_name}', "
            f"severity='{self.severity}', "
            f"message='{self.message}')"
        )