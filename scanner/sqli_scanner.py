import requests

def scan_sqli(url):
    payloads = ["' OR 1=1 --", "' OR 'a'='a"]
    vulnerable = []

    for payload in payloads:
        test_url = f"{url}?id={payload}"
        try:
            response = requests.get(test_url, timeout=5)
            if "error" in response.text.lower() or "sql" in response.text.lower():
                vulnerable.append(test_url)
        except:
            continue

    return vulnerable
