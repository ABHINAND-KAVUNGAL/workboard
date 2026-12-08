# Contributing to WORKBOARD

Thanks for considering a contribution. WORKBOARD is an early-stage project, so bug reports, tests, accessibility improvements, deployment guidance, and security hardening are particularly valuable.

## Before you start

1. Review the [README](README.md) and [roadmap](ROADMAP.md).
2. Search [existing issues](https://github.com/ABHINAND-KAVUNGAL/workboard/issues) for the problem or idea.
3. For major architectural or API changes, open an issue first to discuss scope.
4. Do **not** publish security exploit details in a public issue; follow [SECURITY.md](SECURITY.md).

## Local setup

Install Python 3.10 or newer. No external Python dependencies are required.

```bash
git clone https://github.com/ABHINAND-KAVUNGAL/workboard.git
cd workboard
python3 app.py
```

The app runs at http://127.0.0.1:8000 by default. For tests, a temporary SQLite database is created automatically.

## Tests

Before opening a pull request:

```bash
python3 -m py_compile app.py smoke.py
python3 smoke.py
```

Include additional tests for bug fixes when practical. For front-end changes, describe the browsers, screen sizes, and interactions you manually checked. Never share a real database, passwords, tokens, or personally identifiable data.

## Pull requests

- Use a descriptive title and explain why the change is needed.
- Keep the change focused and describe its user-visible impact.
- Include steps to reproduce a bug and to verify its fix.
- Note any migrations or deployment implications.
- Do not claim a feature is tested unless you actually tested it.
- Agree to make your contribution available under the project's MIT License and confirm you have permission to submit any included code or assets.

Maintainer review and merge are not guaranteed; contributions are evaluated for compatibility, reliability, and maintenance burden.

## Code style

Prefer standard-library Python, clear function names, parameterized SQL, and simple accessible UI. Be careful to preserve existing API behavior unless a breaking change is explicitly intended.
