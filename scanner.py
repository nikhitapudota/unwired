import requests
from bs4 import BeautifulSoup
import re

TRACKERS = [
    "google-analytics", "doubleclick", "facebook", "adservice",
    "hotjar", "quantserve", "scorecardresearch", "mathtag"
]

def scan_site(url):
    result = {"iframes": 0, "insecure": 0, "trackers": []}
    try:
        html = requests.get(url, timeout=10).text
        soup = BeautifulSoup(html, "html.parser")

        # Count iframes
        result["iframes"] = len(soup.find_all("iframe"))

        # Insecure resources
        result["insecure"] = len(re.findall(r'http://', html))

        # Find trackers
        scripts = [s.get("src") for s in soup.find_all("script") if s.get("src")]
        for s in scripts:
            if any(t in s for t in TRACKERS):
                result["trackers"].append(s)

    except Exception as e:
        result["error"] = str(e)
    return result


def calc_privacy_score(data):
    score = 100
    score -= data["iframes"] * 2
    score -= data["insecure"] * 3
    score -= len(data["trackers"]) * 5
    return max(score, 0)
