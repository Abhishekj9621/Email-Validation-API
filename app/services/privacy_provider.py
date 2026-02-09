PRIVACY_PROTECTED_MX_PATTERNS = [
    "google.com",
    "googlemail.com",
    "outlook.com",
    "protection.outlook.com",
    "hotmail.com"
]


def is_privacy_protected(mx_records: list[str]) -> bool:
    for mx in mx_records:
        for pattern in PRIVACY_PROTECTED_MX_PATTERNS:
            if pattern in mx.lower():
                return True
    return False
