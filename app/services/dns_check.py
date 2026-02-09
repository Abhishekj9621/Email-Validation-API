import dns.resolver

def check_domain(domain: str) -> bool:
    """
    Checks if domain resolves to an IP (A or AAAA record).
    """
    try:
        dns.resolver.resolve(domain, "A")
        return True
    except:
        try:
            dns.resolver.resolve(domain, "AAAA")
            return True
        except:
            return False


def get_mx_records(domain: str) -> list:
    """
    Retrieves MX records for mail routing.
    """
    try:
        answers = dns.resolver.resolve(domain, "MX")
        return sorted(
            [str(r.exchange).rstrip('.') for r in answers],
            key=lambda x: x
        )
    except:
        return []
