from models import Violation
from config import (
    VALUE_WARNING_THRESHOLD,
    VALUE_CRITICAL_THRESHOLD,
    MIN_VALUE_ALLOWED,
    REQUIRED_FIELDS,
    SEVERITY_WARNING,
    SEVERITY_MAJOR,
    SEVERITY_CRITICAL,
    ENABLE_DUPLICATE_CHECK,
    ENABLE_VALUE_CHECK,
    ENABLE_REQUIRED_FIELD_CHECK
)

class RuleEngine:
    def __init__(self):
        self.seen_ids = set()

    def validate(self, record):
        violations = []

        # Duplicate id rule
        if ENABLE_DUPLICATE_CHECK:
            if record.record_id in self.seen_ids:
                violations.append(
                    Violation(
                        record.record_id,
                        'Duplicate ID Check',
                        SEVERITY_CRITICAL,
                        f'Duplicate record ID detected: {record.record_id}'
                    )
                )
            else:
                self.seen_ids.add(record.record_id)

        # Value Threshold Rule
        if ENABLE_VALUE_CHECK:
            
            # Less than min allowed value
            if record.value < MIN_VALUE_ALLOWED:
                violations.append(
                    Violation(
                        record.record_id,
                        'Minimum Value Check',
                        SEVERITY_MAJOR,
                        f'Value below allowed minimum: {record.value}'
                    )
                )

            # Value greater than critical threshold
            elif record.value > VALUE_CRITICAL_THRESHOLD:
                violations.append(
                    Violation(
                        record.record_id,
                        'Critical Value Threshold',
                        SEVERITY_CRITICAL,
                        f'Value exceeds critical threshold: {record.value}'
                    )
                )

            # Value greater than warning threshold
            elif record.value > VALUE_WARNING_THRESHOLD:
                violations.append(
                    Violation(
                        record.record_id,
                        'Warning Value Threshold',
                        SEVERITY_WARNING,
                        f'Value exceeds warning threshold: {record.value}'
                    )
                )

        # Required Field Rule
        if REQUIRED_FIELDS:
            if record.timestamp is None:
                violations.append(
                    Violation(
                        record.record_id,
                        'Missing Timestamp',
                        SEVERITY_MAJOR,
                        f'Timestamp field is missing or invalid'
                    )
                )

        return violations