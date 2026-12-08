# WORKBOARD

**A lightweight, self-hostable team task board.**

WORKBOARD is an early-stage, open-source project management app for small teams. It brings task tracking, a three-column Kanban board, user roles, file attachments, and live activity updates into a single application with no paid API dependency.

**[Live demo](https://workboard-sr8z.onrender.com)** · **[Report a bug](https://github.com/ABHINAND-KAVUNGAL/workboard/issues)** · **[Roadmap](ROADMAP.md)**

> **Status:** Functional prototype / MVP. This software has not undergone a professional security audit and should not be used for sensitive or critical business data. The hosted demo may be temporarily unavailable or lose data if it uses ephemeral storage.

## What it does

- **Kanban workflow:** Create, edit, drag, and move tasks through Todo, Doing, and Done.
- **Team accounts:** An administrator can provision member or administrator accounts.
- **Task details:** Add descriptions, deadlines, and assignees.
- **Attachments:** Upload and download files up to 5 MB per attachment.
- **Activity feed:** Server-Sent Events (SSE) notify connected clients about changes.
- **SQLite storage:** A simple database requiring no separate database service.

**Limitations:** WORKBOARD currently has a single shared workspace rather than isolated organizations or projects. Authentication sessions have no expiry, login attempts are not rate-limited, and the app uses Python's built-in HTTP server. SQLite data persistence on a hosted platform depends on the configured disk. When creating a task and selecting a file in the same form submission, the new task is saved but the attachment is not uploaded; edit the newly created task to add its attachment instead.

## Quick start

Requirements: Python 3.10+ and a modern browser. No third-party Python packages are required.

```bash
git clone https://github.com/ABHINAND-KAVUNGAL/workboard.git
cd workboard
python3 app.py
```

Open **http://127.0.0.1:8000** in your browser. On a new *local* database, the first login creates an administrator. Choose a strong password. Do not expose this first-login setup flow to the public internet.

To keep app data in a custom directory:

```bash
WORKBOARD_DATA=./data PORT=8000 python3 app.py
```

For deployments using Render's `RENDER=true` environment variable, the initial administrator login must match the environment values `ADMIN_USERNAME` and `ADMIN_PASSWORD`. Use secrets, never commit credentials, and configure durable storage before relying on the service. A public production deployment should not rely on the current built-in server or security model.

## Testing

The existing smoke test launches a local server using a temporary database and checks user accounts, roles, task operations, attachment retrieval, and activity:

```bash
python3 smoke.py
```

It does **not** provide comprehensive security, concurrency, browser, or mobile testing. GitHub Actions also runs this smoke test and checks Python syntax on pull requests.

## Project structure

```text
app.py          HTTP server, authentication, database, task APIs and SSE
index.html      Responsive front end and Kanban interactions
smoke.py        Local integration smoke test
README.md       Setup, feature summary and limitations
CONTRIBUTING.md How to propose and test changes
SECURITY.md     Security reporting and current boundaries
ROADMAP.md      Proposed improvements
```

## Contributing

Issues, reproducible bug reports, documentation improvements, tests, and code contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first.

## Security

Do not report exploitable security vulnerabilities publicly until the maintainer has had a chance to review them. See [SECURITY.md](SECURITY.md). This is a prototype, not a security-certified product.

## Licence

Released under the [MIT License](LICENSE). Contributions should be yours to license or otherwise lawfully share.

## Maintainer

**Abhinand Kavungal** · [GitHub](https://github.com/ABHINAND-KAVUNGAL)

Built with AI assistance and manual development/testing. The project is currently independently maintained; no claims about user counts, downloads or external contributor activity are made here.
