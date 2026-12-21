# CA Scanner

![CA Scanner](/assets/banner.png)

A simple interactive Python tool for inspecting SSL/TLS certificate chains.

### Features
- **Live domain check** – Connect to any public domain on port 443 and dump the full certificate chain
- **Local file support** – Analyze `.pem`, `.crt`, or `.cer` files (auto-detects PEM vs DER)
- Shows for every certificate:
  - Subject
  - Issuer
  - Validity dates
  - Serial number
  - SHA-256 fingerprint
- Displays OpenSSL verification results for live domains

### Requirements
- Python 3
- OpenSSL available in `$PATH`

### Usage
```bash
python3 ca_scanner.py
