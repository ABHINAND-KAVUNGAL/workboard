# Security policy

## Project maturity

WORKBOARD is an early-stage MVP and is not yet suitable for storing sensitive, confidential, regulated, or business-critical information. There is currently no published security-support SLA, external audit, or guaranteed patch window.

## Reporting a vulnerability

Please **do not open a public GitHub issue containing exploit steps or sensitive information**. Use [GitHub's private vulnerability reporting feature](https://github.com/ABHINAND-KAVUNGAL/workboard/security/advisories/new) if it is enabled for this repository. If that link is unavailable, contact the maintainer privately through an appropriate channel listed on the maintainer's GitHub profile. Do not publish credentials, personal data, or attack details.

A useful report includes the affected version or commit, steps to reproduce in a local test environment, expected vs actual behavior, and the potential impact. Please avoid testing against the publicly hosted demo without permission.

## Known security limitations

- Session tokens are stored in SQLite without an expiry policy.
- Sign-in attempts are not rate-limited.
- The app has one shared task space; accounts are not isolated by organization.
- The built-in Python HTTP server is not a hardened production deployment.
- Attachment access is authenticated but there is no per-task isolation.
- Database persistence depends on reliable storage; hosting configurations may be ephemeral.
- No automated dependency/security audit or penetration test is currently claimed.
- The first local login becomes administrator; never expose an uninitialized local instance publicly.

These are publicly documented risks, not a statement that any specific exploit has been demonstrated.

## Supported versions

No stable security-supported release has been declared yet. Security improvements will be prioritized as the project evolves; users should review the latest repository changes and deploy cautiously.
