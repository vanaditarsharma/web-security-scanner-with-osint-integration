
import whois

def perform_whois_lookup(domain):
    try:
        result = whois.whois(domain)
        return str(result)
    except Exception as e:
        return f"WHOIS lookup failed: {e}"
