def calculate_score(result: dict) -> int:
    score = 100

    # Hard failures
    if not result.get("syntax_valid"):
        return 0

    if not result.get("domain_valid"):
        return 0

    # Disposable emails are almost always bad
    if result.get("disposable"):
        return 10

    if result.get("overall_status") == "no_mail_server":
        return 0

    if result.get("overall_status") == "server_unreachable":
        return 40  # DNS/MX ok but SMTP unreachable

    # Mailbox signals
    mailbox = result.get("mailbox_status")

    if mailbox == "invalid":
        return 0

    # Important new rule
    if mailbox == "server_unreachable":
        return 40

    if mailbox == "greylisted":
        score -= 30

    if mailbox == "unknown":
        score -= 25

    # Catch-all domains are risky
    if result.get("catch_all"):
        score -= 35

    # Role accounts reduce engagement quality
    if result.get("role_account"):
        score -= 15

    # Free providers reduce business value
    if result.get("free_provider"):
        score -= 10

    if result.get("privacy_protected") and result.get("mailbox_status") in ("unknown", "server_unreachable"):
        score -= 20

    # SMTP not reachable reduces confidence
    if not result.get("smtp_reachable"):
        score -= 20

    # Bound score
    score = max(0, min(score, 100))
    return score
