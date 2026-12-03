import re
from urllib.parse import urlparse

FREE_EMAIL = ["gmail.com", "yahoo.com", "outlook.com", "hotmail.com"]

SCAM_PHRASES = [
    "registration fee", "security deposit", "pay fee", "training fee",
    "processing fee", "no interview", "urgent joining", "whatsapp only",
    "send aadhaar", "send pan", "earn per day", "work from home earn",
]

SUSPICIOUS_TLDS = [".xyz", ".top", ".click", ".work", ".online", ".site", ".info"]


def check_text(text):
    t = (text or "").lower()
    return [p for p in SCAM_PHRASES if p in t]


def check_email(email):
    email = (email or "").strip().lower()
    if "@" not in email:
        return False
    domain = email.split("@")[-1]
    return domain in FREE_EMAIL


def check_url(url):
    url = (url or "").strip()
    if not url:
        return []

    flags = []
    try:
        u = urlparse(url if url.lower().startswith("http") else "http://" + url)
        host = (u.netloc or "").lower()
        scheme = u.scheme
    except ValueError:
        return ["Invalid URL"]

    if not host:
        return ["Invalid URL"]

    if scheme != "https":
        flags.append("No HTTPS")
    if re.match(r"\d+\.\d+\.\d+\.\d+", host):
        flags.append("IP address URL")
    if any(w in host for w in ["career", "hiring", "recruit", "jobs"]) and "-" in host:
        flags.append("Suspicious domain name")
    if any(host.endswith(t) for t in SUSPICIOUS_TLDS):
        flags.append("Suspicious domain ending")
    if host.count(".") > 3:
        flags.append("Too many subdomains")
    return flags


if __name__ == "__main__":
    print(check_text("Pay registration fee Rs 2000. No interview, urgent joining!"))
    print(check_email("hr.company@gmail.com"))
    print(check_url("http://careers-hiring.xyz/apply"))
    print(check_url("http://[abc"))
    print(check_email("no-at-sign"))