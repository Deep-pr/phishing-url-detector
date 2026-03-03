from django.shortcuts import render
import re

def check_url_logic(url):

    if url.strip() == "":
        return "Invalid Input ⚠ Please enter a URL"

    if not (url.startswith("http://") or url.startswith("https://")):
        return "Invalid URL Format ❌"

    if "." not in url:
        return "Invalid URL Format ❌"

    score = 0

    if len(url) > 50:
        score += 1

    if "@" in url:
        score += 1

    if url.count(".") > 3:
        score += 1

    ip_pattern = r'\d+\.\d+\.\d+\.\d+'
    if re.search(ip_pattern, url):
        score += 1

    suspicious_words = ["login", "verify", "update", "bank", "secure"]
    for word in suspicious_words:
        if word in url.lower():
            score += 1

    if score >= 1:
        return "Phishing ❌"
    else:
        return "Safe ✅"


def home(request):
    result = None

    if request.method == "POST":
        url = request.POST.get("url")
        result = check_url_logic(url)

    return render(request, "home.html", {"result": result})