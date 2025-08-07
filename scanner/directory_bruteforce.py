import requests

def brute_force_directories(base_url):
    wordlist = ["admin", "login", "dashboard", "uploads", "config", "images", "css", "js"]
    found_paths = []

    if not base_url.endswith("/"):
        base_url += "/"

    for word in wordlist:
        url = base_url + word
        try:
            response = requests.get(url, timeout=3)
            if response.status_code in [200, 301, 302]:
                found_paths.append(url)
        except requests.RequestException:
            continue  # skip unreachable paths

    return found_paths
