# Google Gruyere Security Assessment

A web application security assessment of **Google Gruyere**, Google's intentionally vulnerable practice app, plus a Python tool for checking security headers.

> **Legal notice:** All testing in this project targets Gruyere (a deliberately vulnerable training app) or local instances. Never test systems without explicit written permission.

## Goals
- Find and document common web vulnerabilities (XSS, CSRF, path traversal, info disclosure, privilege escalation)
- Write professional, reproducible vulnerability reports
- Build a small automation tool
- Learn the responsible disclosure process (Google VRP)

## Repository structure
```
scripts/header_scanner.py   Security header checker
reports/                    One report per finding
docs/methodology.md         Testing approach and tools
docs/findings-summary.md    Summary table of all findings
```

## Setup
```bash
pip install requests
python scripts/header_scanner.py https://example.com
```
Start Gruyere at https://google-gruyere.appspot.com/ (get your own instance ID) or run it locally.

## Tools used
Burp Suite Community / OWASP ZAP, browser DevTools, Python 3.

## Findings
See [docs/findings-summary.md](docs/findings-summary.md).

## References
- Google Gruyere: https://google-gruyere.appspot.com/
- Google Bug Hunters: https://bughunters.google.com
- OWASP Top 10: https://owasp.org/Top10/
- CVSS calculator: https://www.first.org/cvss/calculator/3.1

## License
MIT
