# Security Policy

We take the security of the Courier Service System seriously. Thank you for
helping keep it and its users safe.

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 2.0.x   | ✅        |
| < 2.0   | ❌ (legacy scripts, not maintained) |

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

Instead, report them privately:

- **Email:** [aashish@marketdoctorsonline.com](mailto:aashish@marketdoctorsonline.com)
- Or use GitHub's **[Private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability)**
  via the repository's **Security** tab.

Please include:

- A description of the vulnerability and its impact.
- Steps to reproduce (proof of concept if possible).
- Affected version(s) and environment.

### What to expect

- **Acknowledgement** within 72 hours.
- A fix or mitigation plan communicated within a reasonable timeframe.
- Credit in the release notes if you'd like it.

## Security Practices in This Project

- **Parameterized SQL** — all queries use parameter binding; no user input is
  concatenated into SQL statements.
- **Password hashing** — salted PBKDF2-HMAC-SHA256 (240,000 iterations) with
  constant-time verification. Passwords are never stored or logged in plain text.
- **No hardcoded secrets** — credentials are loaded from environment variables /
  `.env`, which is git-ignored.
- **Input validation** — usernames, passwords, and mobile numbers are validated
  before use.
- **Least information on failure** — login errors are generic to avoid user
  enumeration.

If you find a place where these practices are not followed, that itself is worth
reporting. Thank you! 🙏
