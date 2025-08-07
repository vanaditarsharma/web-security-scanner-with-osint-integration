# scanner/xss.py

import requests

def scan_xss(url):
    payloads = ["<script>alert('XSS')</script>", "'><img src=x onerror=alert(1)>"]
    vulnerable = []

    for payload in payloads:
        test_url = f"{url}?q={payload}"
        try:
            response = requests.get(test_url, timeout=5)
            if payload in response.text:
                vulnerable.append(test_url)
        except Exception:
            continue

    return vulnerable
