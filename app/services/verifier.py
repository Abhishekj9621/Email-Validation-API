import asyncio
from app.services.syntax import check_syntax
from app.services.dns_check import check_domain, get_mx_records
from app.services.smtp_check import (
    check_mailbox_with_retry,
    detect_catch_all
)
from app.services.scoring import calculate_score
from app.services.disposable import is_disposable
from app.services.role import is_role_account
from app.services.free_provider import is_free_provider
from app.services.privacy_provider import is_privacy_protected



def verify_email(email: str):
    result = {
        "email": email,
        "syntax_valid": False,
        "domain_valid": False,
        "mx_records": [],
        "smtp_reachable": False,
        "mailbox_status": None,
        "catch_all": None,
        "disposable": False,
        "role_account": False,
        "overall_status": "invalid",
        "free_provider": False,
        "privacy_protected": False,
        "score": 0
    }

    # Syntax check
    syntax = check_syntax(email)
    if not syntax["valid"]:
        result["overall_status"] = "invalid_syntax"
        result["score"] = calculate_score(result)
        return result

    result["syntax_valid"] = True
    email = syntax["normalized_email"]
    domain = email.split("@")[1]

    if is_free_provider(domain):
        result["free_provider"] = True


    # Role account detection
    if is_role_account(email):
        result["role_account"] = True

    # Disposable detection (EARLY EXIT)
    if is_disposable(domain):
        result["domain_valid"] = True
        result["disposable"] = True
        result["overall_status"] = "disposable_email"
        result["score"] = calculate_score(result)
        return result

    # Domain DNS check
    if not check_domain(domain):
        result["overall_status"] = "invalid_domain"
        result["score"] = calculate_score(result)
        return result

    result["domain_valid"] = True

    # MX lookup
    mx_records = get_mx_records(domain)
    if not mx_records:
        result["overall_status"] = "no_mail_server"
        result["score"] = calculate_score(result)
        return result

    result["mx_records"] = mx_records

    if is_privacy_protected(mx_records):
        result["privacy_protected"] = True

    # SMTP verification (single connection per check)
    for mx in mx_records:

        result["smtp_reachable"] = True

        status = asyncio.run(check_mailbox_with_retry(mx, email))
        result["mailbox_status"] = status

        if status == "valid":
            catch_all = asyncio.run(detect_catch_all(mx, email))
            result["catch_all"] = catch_all
            result["overall_status"] = "risky_catch_all" if catch_all else "valid"

        elif status == "invalid":
            result["overall_status"] = "invalid_mailbox"

        elif status == "greylisted":
            result["overall_status"] = "risky_greylist"

        else:
            result["overall_status"] = "unknown"

        result["score"] = calculate_score(result)
        return result

    # No SMTP servers responded
    result["overall_status"] = "server_unreachable"
    result["score"] = calculate_score(result)
    return result
