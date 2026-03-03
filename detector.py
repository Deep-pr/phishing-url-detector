import re
from urllib.parse import urlparse

def check_url(url):

    # 1️⃣ Empty check
    if url.strip() == "":
        return "Invalid Input ⚠ Please enter a URL"

    # 2️⃣ Proper URL format check
    if not (url.startswith("http://") or url.startswith("https://")):
        return "Invalid URL Format ❌ Must start with http:// or https://"

    parsed = urlparse(url)
    domain = parsed.netloc

    if "." not in domain:
        return "Invalid URL Format ❌ Missing domain"

    score = 0
    reasons = []

    # 3️⃣ Long URL
    if len(url) > 75:
        score += 1
        reasons.append("URL too long")

    # 4️⃣ Contains @ symbol
    if "@" in url:
        score += 2
        reasons.append("@ symbol detected")

    # 5️⃣ Too many dots (subdomain attack)
    if domain.count(".") > 3:
        score += 1
        reasons.append("Too many subdomains")

    # 6️⃣ IP address instead of domain
    ip_pattern = r"^\d{1,3}(\.\d{1,3}){3}$"
    if re.match(ip_pattern, domain):
        score += 2
        reasons.append("IP address used instead of domain")

    # 7️⃣ Hyphen in domain (paypal-secure-login.com)
    if "-" in domain:
        score += 1
        reasons.append("Hyphen in domain")

    # 8️⃣ Suspicious words
    suspicious_words = [
        "login", "verify", "update", "bank",
        "secure", "account", "free", "bonus",
        "confirm", "password"
    ]

    for word in suspicious_words:
        if word in url.lower():
            score += 1
            reasons.append(f"Suspicious word: {word}")

    # 9️⃣ URL shorteners
    shorteners = [
        "bit.ly", "tinyurl.com", "goo.gl",
        "t.co", "is.gd", "buff.ly"
    ]

    for short in shorteners:
        if short in domain:
            score += 2
            reasons.append("URL shortener detected")

    # 🔟 HTTPS but suspicious words
    if url.startswith("https://") and any(word in url.lower() for word in suspicious_words):
        score += 1
        reasons.append("Fake HTTPS trust trick")

    # Final Decision
    if score >= 3:
        return f"Phishing ❌ (Risk Score: {score})"
    elif score == 2:
        return f"Suspicious ⚠ (Risk Score: {score})"
    else:
        return f"Safe ✅ (Risk Score: {score})"


# Test mode (only for local testing)
if __name__ == "__main__":
    url = input("Enter URL: ")
    result = check_url(url)
    print(result)