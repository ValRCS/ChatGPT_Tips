# Persistent execution policy templates (v0.1)

These examples are **not active configuration**. Apply only after a human has reviewed the installed version, environment and task requirements. [Research](../../reports/2026-12-30-persistent-mode-security-and-preflight.md) · [Preflight workflow](../../workflows/persistent-preflight/README.md).

- [Permission matrix and approval contract](permission-policy.md)
- [Supervised/offline config example](config.supervised.toml.example)
- [Managed restrictions example](requirements.toml.example)
- [Global AGENTS.md example](AGENTS.global.md.example)
- [Project AGENTS.md example](AGENTS.project.md.example)

A prompt is advisory. Configure OS access, sandbox, credentials and connector grants independently. Do not put these examples into effect by blindly overwriting existing files. On managed installations, administrator configuration takes precedence. Confirm effective permissions in the actual agent session and all delegated contexts, not just a human shell.
