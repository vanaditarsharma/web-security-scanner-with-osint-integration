# web-security-scanner-with-osint-integration
# Web Vulnerability Scanner - GUI Based 🕵️‍♂️💻

This project is a **Python-based Web Vulnerability Scanner** with a simple GUI, built for educational and cybersecurity research purposes.

## 🔍 Features

- **SQL Injection Scanner** (`sqli_scanner.py`)
- **Cross-Site Scripting (XSS) Detector** (`xss.py`)
- **Directory Bruteforcer** (`directory_bruteforce.py`)
- Uses **custom wordlists** for subdomains and directories
- Clean output and logging using custom `logger.py`
- Utilities wrapped in a `helper.py` for code reuse
- GUI frontend (coming soon / under development)

## 📁 Project Structure

```
web-vuln-scanner/
│
├── directory_bruteforce.py      # Directory discovery tool
├── sqli_scanner.py              # SQL injection detection script
├── xss.py                       # XSS vulnerability tester
├── common_dirs.txt              # Wordlist for directory brute-forcing
├── subdomains.txt               # Wordlist for subdomain discovery
│
├── utils/
│   ├── __init__.py
│   ├── helper.py                # Helper functions
│   └── logger.py                # Logging utility
│
└── README.md                    # Project documentation
```

## ▶️ How to Run

1. Create virtual environment:
    ```bash
    python -m venv venv
    ```

2. Activate it:
    - On **Windows**:
      ```bash
      venv\Scripts\activate
      ```
    - On **Linux/macOS**:
      ```bash
      source venv/bin/activate
      ```

3. Install required libraries:
    ```bash
    pip install -r requirements.txt
    ```

4. Run a tool:
    ```bash
    python sqli_scanner.py -u "http://example.com/page.php?id=1"
    ```

## 📦 Dependencies

- `requests`
- `argparse`
- `logging`

(These will be added to `requirements.txt`)

## ⚠️ Disclaimer

This tool is for **educational use only**. Do **NOT** use it on websites you don’t own or have permission to test. Unauthorized testing is illegal and unethical.

## 👩‍💻 Author

Vanadita R Sharma

