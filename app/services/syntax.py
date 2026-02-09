from email_validator import validate_email, EmailNotValidError

def check_syntax(email: str) -> dict:
    """
    Validates email format and normalization.
    """
    try:
        valid = validate_email(email)
        return {
            "valid": True,
            "normalized_email": valid.email
        }
    except EmailNotValidError as e:
        return {
            "valid": False,
            "error": str(e)
        }
