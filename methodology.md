# Methodology

1. **Recon:** map pages, forms, parameters, cookies.
2. **Intercept:** proxy traffic through Burp/ZAP and inspect requests.
3. **Test:** XSS, CSRF, path traversal, info disclosure, privilege escalation, cookie manipulation.
4. **Document:** one report per finding using reports/TEMPLATE.md.
5. **Score:** rate with CVSS 3.1.
6. **Remediate:** propose a fix for each issue.

## Checklist
- [ ] Reflected XSS
- [ ] Stored XSS
- [ ] CSRF
- [ ] Path traversal
- [ ] Information disclosure
- [ ] Privilege escalation
- [ ] Cookie manipulation
- [ ] Security header review (scripts/header_scanner.py)
