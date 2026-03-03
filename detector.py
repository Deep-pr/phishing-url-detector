import re

def check_url(url):

    # 1️⃣ Empty check
    if url.strip() == "":
        return "Invalid Input ⚠ Please enter a URL"

    # 2️⃣ Basic format check
    if not (url.startswith("http://") or url.startswith("https://")):
        return "Invalid URL Format ❌ Must start with http:// or https://"

    if "." not in url:
        return "Invalid URL Format ❌ Missing domain"

    score = 0

    # 3️⃣ Long URL
    if len(url) > 50:
        score += 1

    # 4️⃣ Contains @
    if "@" in url:
        score += 1

    # 5️⃣ Too many dots
    if url.count(".") > 3:
        score += 1

    # 6️⃣ IP address
    ip_pattern = r'\d+\.\d+\.\d+\.\d+'
    if re.search(ip_pattern, url):
        score += 1

    # 7️⃣ Suspicious words
    suspicious_words = ["login", "verify", "update", "bank", "secure"]
    for word in suspicious_words:
        if word in url.lower():
            score += 1

    if score >= 1:
        return "Phishing ❌"
    else:
        return "Safe ✅"


# Test
url = input("Enter URL: ")
result = check_url(url)
print(result)