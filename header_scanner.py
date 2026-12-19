#!/usr/bin/env python3
"""Check a URL for common HTTP security headers.
Only use on sites you own or have permission to test."""
import sys
import requests

HEADERS = {
    "Content-Security-Policy": "Mitigates XSS and data injection",
    "Strict-Transport-Security": "Forces HTTPS",
    "X-Frame-Options": "Prevents clickjacking",
    "X-Content-Type-Options": "Prevents MIME sniffing",
    "Referrer-Policy": "Controls referrer leakage",
    "Permissions-Policy": "Restricts browser features",
}

def scan(url):
    r = requests.get(url, timeout=10)
    print(f"\nScanning {url} (status {r.status_code})\n")
    missing = 0
    for name, why in HEADERS.items():
        if name in r.headers:
            print(f"[+] {name}: present")
        else:
            missing += 1
            print(f"[-] {name}: MISSING  ({why})")
    for c in r.cookies:
        flags = []
        if not c.secure:
            flags.append("no Secure")
        if not c.has_nonstandard_attr("HttpOnly"):
            flags.append("no HttpOnly")
        if flags:
            print(f"[!] Cookie '{c.name}': {', '.join(flags)}")
    print(f"\n{missing}/{len(HEADERS)} headers missing")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python header_scanner.py <url>")
    url = sys.argv[1]
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    scan(url)
