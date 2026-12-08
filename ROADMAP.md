# WORKBOARD roadmap

This is a **proposed development plan**, not a promise of delivery dates or evidence that a feature is already implemented.

## Next: reliability and developer experience

- [ ] Fix attachment upload when creating a task for the first time.
- [ ] Extend automated tests to cover malformed requests, authentication failures, cookies, and permission boundaries.
- [ ] Add an accessible, tested mobile interaction for moving tasks.
- [ ] Capture authentic screenshots from a local/demo instance for the README.
- [ ] Improve error handling and failure recovery for the live event stream.
- [ ] Document durable SQLite hosting and backup/restore practices.

## Security and deployment

- [ ] Add expiring, revocable sessions and appropriate cookie settings for configurable HTTPS deployments.
- [ ] Rate-limit authentication attempts and add safer account recovery/initialization.
- [ ] Improve HTTP security headers and attachment validation.
- [ ] Migrate from the built-in HTTP server to a supported production architecture.
- [ ] Add automated security and authorization regression tests.
- [ ] Define a responsible disclosure process with a private contact channel.

## Collaboration and scalability

- [ ] Implement isolated project/workspace memberships and fine-grained authorization.
- [ ] Improve activity feed filtering and user-facing notifications.
- [ ] Evaluate PostgreSQL for multi-instance deployments and managed file storage.
- [ ] Add export, import, and backup workflows.
- [ ] Evaluate keyboard accessibility and cross-browser usability.

## Community

- [ ] Publish a release only after verifying installation, regression tests, and documentation.
- [ ] Add real, properly attributed screenshots and reproducible demo data.
- [ ] Triage incoming issues and tag beginner-friendly improvements where appropriate.
- [ ] Record meaningful contributions and releases transparently.

WORKBOARD does not claim adoption metrics, dependent repositories, external maintainers, or security guarantees that have not been independently verified.
