DISPOSABLE_DOMAINS = {
    "mailinator.com",
    "tempmail.com",
    "10minutemail.com",
    "guerrillamail.com",
    "trashmail.com",
    "yopmail.com",
    "fakeinbox.com",
    "dispostable.com",
    "temp-mail.org",
    "getnada.com"
}


def is_disposable(domain: str) -> bool:
    return domain.lower() in DISPOSABLE_DOMAINS
