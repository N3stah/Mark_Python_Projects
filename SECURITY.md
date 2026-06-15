# Security Policy

## Supported Versions

The following versions of our portfolio projects are currently being maintained with security updates:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |
| < 1.0.0 | :x:                |

## Reporting a Vulnerability

We take the security and integrity of our codebase seriously. If you discover any security vulnerabilities, credential exposures, or security flaws across any project folder (00-21), please do not open a public GitHub issue. 

Instead, please report vulnerabilities responsibly by reaching out via the following channel:

* **Direct Contact:** Please report the details directly to the project maintainer or via the designated team review channel.

### What to Include in a Report
When submitting a security report, please provide:
1. A clear description of the vulnerability or exposed asset.
2. The specific project directory name (e.g., `06_Currency_Converter` or `21_Weather_App`).
3. Steps to reproduce the security flaw or a screenshot if applicable.

### Secret Management Best Practices
As part of our commitment to secure engineering:
* All third-party production keys (e.g., OpenWeatherMap APIs, Google GenAI SDK tokens) must be isolated locally using `.env` configurations or explicit placeholder injection strings.
* Sensitive authentication variables and credentials must never be committed to source tracking control.