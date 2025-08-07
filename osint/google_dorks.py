import requests

def perform_google_dorks(target):
    dorks = {
        "Directory Listing": f"site:{target} intitle:index.of",
        "PHP Files": f"site:{target} ext:php",
        "Login Pages": f"site:{target} inurl:login",
        "Exposed Database Files": f"site:{target} ext:sql | ext:dbf | ext:mdb",
        "Config Files": f"site:{target} ext:xml | ext:conf | ext:cnf | ext:reg | ext:inf | ext:rdp | ext:cfg | ext:txt",
        "Backup Files": f"site:{target} ext:bkf | ext:bkp | ext:bak | ext:old | ext:backup",
        "Log Files": f"site:{target} ext:log",
        "Sensitive Directories": f"site:{target} inurl:/admin | inurl:/login | inurl:/phpmyadmin | inurl:/webmail",
        "WordPress Admin": f"site:{target} inurl:wp-admin",
        "Exposed Documents": f"site:{target} ext:doc | ext:docx | ext:pdf | ext:rtf | ext:sxw | ext:psw | ext:ppt"
    }

    results = []

    for label, dork in dorks.items():
        query = requests.utils.quote(dork)
        url = f"https://www.google.com/search?q={query}"
        results.append(f"{label}:\n{url}\n")

    return results
