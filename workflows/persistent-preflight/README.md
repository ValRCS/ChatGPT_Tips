# Persistent mode security and preflight (v0.1)

[Research dated 2026-12-30](../../reports/2026-12-30-persistent-mode-security-and-preflight.md) · [Policy templates](../../configuration/persistent-mode/README.md) · [Hyper-V guide](hyper-v.md) · [Acceptance gate](acceptance.md) · [Validation record](validation.md)

## Two-stage workflow

1. Choose a disposable repository/guest or cloud workspace; inventory required capabilities. Configure isolation and scoped credentials outside the agent. Do not attach unrelated folders or applications.
2. With Persistent disabled, run a capability assessment **from the actual agent session** (same sandbox, user, environment, client and workspace). A terminal opened by the human may have broader rights. Verify delegated agents separately if used.
3. Run offline probes below, then opt into only the specific remote tests needed. Complete the manual acceptance gate; do not infer GO from machine-script exit 0.
4. Fix failures outside the agent; repeat checks. Review scope and acceptance tests. Only then activate native Persistent (or supported Goal fallback).
5. Observe usage and progress, stop on budget or blocker, review changes and test evidence, cancel task-owned processes, revoke temporary credentials, and merge manually.

## Run (trusted workspace only)

Linux: Bash 4+, Git, Codex (or its CLI binary available in PATH); GNU timeout for network probes. Windows: PowerShell 7+, Git, Codex, OpenSSH if needed. No dependency installation. Additional tools are checked for presence, not versions or actual capability. Scripts assume trusted local executable paths, Git config, SSH config and credential helpers; malicious config can execute code. Do not run probes in an unreviewed checkout.

```bash
bash preflight.sh --workspace /path/to/checkout --tool python3
bash preflight.sh --workspace /path/to/checkout --network \
  --remote https://github.com/example/project.git --ssh agent@dev.example.org
```

```powershell
pwsh -NoProfile -File ./preflight.ps1 -Workspace C:\dev\project -Tool python
pwsh -NoProfile -File ./preflight.ps1 -Workspace C:\dev\project -Network `
  -Remote https://github.com/example/project.git -SshTarget agent@dev.example.org
```

Supply credential-free approved URLs. Use verified host keys already installed by the operator. Remote probes are opt-in and bounded; they make read-only Git HEAD requests and execute only `true` on an authorized Unix SSH host. Authentication can trigger configured helpers and remote access logs; strict key checking is not a guarantee of egress confinement. Git/SSH configuration and firewall must be reviewed independently. No arbitrary host scans or destructive write tests. No credentials or raw native errors printed.

Output: tab-separated CHECK, STATUS, EVIDENCE. PASS means only the narrow check passed; FAIL means a discovered deficiency; UNVERIFIED means evidence is still required; NOT REQUIRED means omitted for that particular probe, subject to operator review. Exit 0 = no detected automated failures, **not GO**; exit 1 = failure; exit 2 = invalid arguments. All runs retain a manual NO-GO gate, by design. Offline runs never initiate remote probes. No automatic writes, Git pushes, configuration changes or secret inspection. The script does not prove a readable/writable root excludes other files; check the independent boundaries.

## Prompt: preflight only

> Inspect the exact execution context, run the preflight scripts with only approved targets, and fill the acceptance gate. Do not implement the objective yet. Do not inspect secrets, change permissions, install tools, push, access unrelated data, or test real destructive operations. Record evidence and versions, classify each capability, and stop with GO or NO-GO. A detected failure or missing required evidence is NO-GO.

## Prompt: bounded autonomous work

> Objective: [deliverable]. Acceptance: [tests and thresholds]. Scope: [workspace, branch, authorized services]. Work within the reviewed policy; plan, implement, test and correct failures. Do not expand privileges. Stop on success, missing authorization, repeated failure, or [time/usage budget]. Report status, changed files, test output, commit identifiers and remaining defects. Do not merge or deploy. Do not continue polishing after completion.

The prompt sets intent, not a hard runtime quota. Keep independent cancellation and budget monitoring.
