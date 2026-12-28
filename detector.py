from urllib.parse import urlparse
import ipaddress


def extract_url_features(url):

    url = url.strip()

    if "://" not in url:
        url = "https://" + url

    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    # Check whether hostname is an IP address
    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    suspicious_words = [
        "login", "verify", "account",
        "update", "password", "secure"
    ]

    features = {
        "url_length": len(url),
        "domain_length": len(hostname),
        "dot_count": hostname.count("."),
        "subdomain_count": max(0, len(hostname.split(".")) - 2),
        "has_https": int(parsed.scheme == "https"),
        "has_ip": has_ip,
        "has_at_symbol": int("@" in url),
        "has_punycode": int("xn--" in hostname.lower()),
        "has_suspicious_keyword": int(
            any(word in url.lower() for word in suspicious_words)
        )
    }

    return features

def analyze_url(url):

    result = {
        "score": 0,
        "reasons": []
    }

    url = url.strip()

    if not url:
        return {
            "valid": False,
            "score": 0,
            "reasons": ["Please enter a URL."]
        }

    if "://" not in url:
        url = "https://" + url

    result["features"] = extract_url_features(url)


    try:
        parsed = urlparse(url)
        hostname = parsed.hostname

        if parsed.scheme not in ["http", "https"] or not hostname:
            raise ValueError

        # Check whether hostname is an IP address
        try:
            ipaddress.ip_address(hostname)
            result["score"] += 25
            result["reasons"].append(
                "Website uses an IP address instead of a domain name."
            )
        except ValueError:
            pass

        # Check for @ symbol
        if "@" in url:
            result["score"] += 25
            result["reasons"].append(
                "URL contains an @ symbol."
            )

        # Check for unusually long URLs
        if len(url) > 100:
            result["score"] += 10
            result["reasons"].append(
                "URL is unusually long."
            )

        # Check for suspicious words
        suspicious_words = [
            "login", "verify", "account",
            "update", "password", "secure"
        ]

        for word in suspicious_words:
            if word in url.lower():
                result["score"] += 10
                result["reasons"].append(
                    f"Contains the keyword: {word}"
                )
                break

        # Check for excessive subdomains
        if len(hostname.split(".")) > 4:
            result["score"] += 15
            result["reasons"].append(
                "Domain contains many subdomains."
            )

        # Check for punycode
        if "xn--" in hostname.lower():
            result["score"] += 20
            result["reasons"].append(
                "Domain contains encoded international characters."
            )

        # Check for HTTP
        if parsed.scheme == "http":
            result["score"] += 10
            result["reasons"].append(
                "Website does not use HTTPS."
            )

        result["score"] = min(result["score"], 100)

        result["valid"] = True

        if result["score"] >= 50:
            result["category"] = "High Risk"
        elif result["score"] >= 20:
            result["category"] = "Suspicious"
        else:
            result["category"] = "Low Risk"

        if not result["reasons"]:
            result["reasons"].append(
                "No configured suspicious indicators were detected."
            )

        return result

    except ValueError:
        return {
            "valid": False,
            "score": 0,
            "reasons": ["Invalid URL format."]
        }
