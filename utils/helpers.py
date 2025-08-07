# utils/helper.py

import requests

def is_url_alive(url):
    try:
        response = requests.head(url, timeout=5)
        return response.status_code < 400
    except requests.RequestException:
        return False

def format_url(url):
    if not url.startswith("http"):
        return "http://" + url
    return url.strip().rstrip('/')
