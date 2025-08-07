import customtkinter as ctk
from tkinter import messagebox
from scanner.xss import scan_xss
from scanner.sqli_scanner import scan_sqli
from scanner.directory_bruteforce import brute_force_directories
from osint.whois_lookup import perform_whois_lookup
from osint.subdomain_enum import enumerate_subdomains
from osint.google_dorks import perform_google_dorks
from report.report_generator import generate_report
import json

# Setup customtkinter theme
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

class WebScannerGUI(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Web Vulnerability Scanner with OSINT")
        self.geometry("800x600")
        self.resizable(False, False)

        self.heading = ctk.CTkLabel(self, text="Web Vulnerability Scanner", font=("Arial", 24, "bold"))
        self.heading.pack(pady=20)

        self.url_entry = ctk.CTkEntry(self, width=600, placeholder_text="Enter target URL (e.g., http://example.com)")
        self.url_entry.pack(pady=10)

        self.options_frame = ctk.CTkFrame(self)
        self.options_frame.pack(pady=10)

        self.scan_options = {
            "XSS Scan": ctk.CTkCheckBox(self.options_frame, text="XSS Scan"),
            "SQLi Scan": ctk.CTkCheckBox(self.options_frame, text="SQL Injection"),
            "Directory Bruteforce": ctk.CTkCheckBox(self.options_frame, text="Directory Bruteforce"),
            "WHOIS Lookup": ctk.CTkCheckBox(self.options_frame, text="WHOIS Lookup"),
            "Subdomain Enum": ctk.CTkCheckBox(self.options_frame, text="Subdomain Enumeration"),
            "Google Dorks": ctk.CTkCheckBox(self.options_frame, text="Google Dorks")
        }

        for cb in self.scan_options.values():
            cb.pack(anchor="w", padx=10)

        self.start_button = ctk.CTkButton(self, text="Start Scan", command=self.start_scan)
        self.start_button.pack(pady=20)

        self.output_text = ctk.CTkTextbox(self, height=200, width=700)
        self.output_text.pack(pady=10)

        self.clear_button = ctk.CTkButton(self, text="Clear Output", command=lambda: self.output_text.delete("1.0", "end"))
        self.clear_button.pack(pady=5)

        self.generate_report_button = ctk.CTkButton(
            master=self,
            text="Generate PDF Report",
            command=self.generate_pdf_report
        )
        self.generate_report_button.pack(pady=10)

    def start_scan(self):
        target = self.url_entry.get().strip()
        if not target:
            messagebox.showerror("Error", "Please enter a target URL.")
            return

        self.output_text.delete("1.0", "end")
        self.output_text.insert("end", f"🔍 Starting scan for: {target}\n")

        findings = {}

        for label, cb in self.scan_options.items():
            if cb.get():
                self.output_text.insert("end", f"✅ {label} selected.\n")

                if label == "XSS Scan":
                    results = scan_xss(target)
                    findings["XSS Scan"] = results or ["No XSS vulnerabilities found."]
                    for r in findings["XSS Scan"]:
                        self.output_text.insert("end", f"  - {r}\n")

                elif label == "SQLi Scan":
                    results = scan_sqli(target)
                    findings["SQL Injection"] = results or ["No SQLi vulnerabilities found."]
                    for r in findings["SQL Injection"]:
                        self.output_text.insert("end", f"  - {r}\n")

                elif label == "Directory Bruteforce":
                    results = brute_force_directories(target)
                    findings["Open Directories"] = results or ["No open directories found."]
                    for r in findings["Open Directories"]:
                        self.output_text.insert("end", f"  - {r}\n")

                elif label == "WHOIS Lookup":
                    result = perform_whois_lookup(target)
                    findings["WHOIS Info"] = [result]
                    self.output_text.insert("end", f"🔎 WHOIS Information:\n{result}\n")

                elif label == "Subdomain Enum":
                    results = enumerate_subdomains(target)
                    findings["Subdomains"] = results or ["No subdomains found."]
                    for r in findings["Subdomains"]:
                        self.output_text.insert("end", f"  - {r}\n")

                elif label == "Google Dorks":
                    results = perform_google_dorks(target)
                    findings["Google Dorks"] = results
                    for r in findings["Google Dorks"]:
                        self.output_text.insert("end", f"  - {r}\n")

        # Save to JSON
        result_data = {
            "target": target,
            "findings": findings
        }

        with open("output/scan_results.json", "w") as f:
            json.dump(result_data, f, indent=4)

        self.output_text.insert("end", "\n📄 Generating PDF report...\n")
        pdf_path = generate_report("scan_report", target, findings)
        self.output_text.insert("end", f"✅ Report saved to: {pdf_path}\n")
        self.output_text.insert("end", "\n✅ Scan complete.\n")

    def generate_pdf_report(self):
        try:
            with open("output/scan_results.json", "r") as f:
                data = json.load(f)

            target = data.get("target", "Unknown Target")
            findings = data.get("findings", {})

            filename = "report_" + target.replace("http://", "").replace("https://", "").replace("/", "_")
            path = generate_report(filename, target, findings)

            messagebox.showinfo("Success", f"PDF Report generated:\n{path}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate report:\n{str(e)}")


if __name__ == "__main__":
    app = WebScannerGUI()
    app.mainloop()
