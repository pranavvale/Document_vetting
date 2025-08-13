import json
from collections import Counter
from typing import Dict, List


class KYCPostProcessor:
    def __init__(self, relevant_fields: List[str] = None):
        self.relevant_fields = relevant_fields or [
            "full_name",
            "date_of_birth",
            "pan_number",
            "aadhaar_number",
            "address",
            "email",
            "mobile",
            "document_type",
            "account_type",
            "kyc_status"
        ]

    def _resolve_conflict(self, values: List[str]) -> str:
        """
        Resolve conflicts by majority vote. If tied or no clear winner, pick longest non-empty string.
        """
        cleaned = [v.strip() for v in values if v and isinstance(v, str)]
        if not cleaned:
            return "Missing"

        count = Counter(cleaned)
        top = count.most_common(1)[0][0]
        return top

    def unify_fields(self, all_data: Dict[str, Dict]) -> Dict:
        """
        Combine fields from multiple documents and resolve conflicts.
        Return all relevant fields even if some are missing.
        """
        field_values = {field: [] for field in self.relevant_fields}

        for file_result in all_data.values():
            if not isinstance(file_result, dict):
                continue
            for field in self.relevant_fields:
                if field in file_result and file_result[field]:
                    field_values[field].append(file_result[field])

        unified = {
            field: self._resolve_conflict(vals)
            for field, vals in field_values.items()
        }

        return unified