ROLE_PREFIXES = {
    "admin",
    "administrator",
    "info",
    "support",
    "sales",
    "contact",
    "help",
    "billing",
    "team",
    "hr",
    "office",
    "enquiry",
    "marketing",
    "service",
    "hello",
    "noreply",
    "no-reply",
    "postmaster",
    "webmaster"
}


def is_role_account(email: str) -> bool:
    local_part = email.split("@")[0].lower()
    return local_part in ROLE_PREFIXES
