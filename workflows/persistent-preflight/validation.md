# Validation record — 2026-12-30

Environment: Linux execution workspace; Bash, Git, Python 3 and GNU timeout available. No PowerShell 7 runtime present. Test repositories and mock executables were temporary; no real network probes, remote pushes, credential checks or privileged operations were performed. No native Persistent session was started.

| Check | Result |
| --- | --- |
| Bash syntax (`bash -n preflight.sh`) | PASS |
| Python regression suite | 7 passed; 3 skipped |
| Offline path, no remote access or worktree mutation | PASS |
| Missing tool, missing workspace | PASS |
| Invalid options, credential-bearing URL and SSH target rejection | PASS |
| Mismatched Git origin blocks remote call | PASS |
| Explicit opt-in mock Git and SSH success and SSH failure | PASS |
| TOML example syntax (Python tomllib) | PASS (both files; not schema or runtime enforcement) |
| PowerShell parser, invalid args, missing workspace | UNVERIFIED (skipped: no pwsh) |
| Native Windows sandbox, live SSH, GitHub writes, cloud and Hyper-V | UNVERIFIED |

Manual review of PowerShell checks covers argument handling, bounded process execution, redirected output, explicit destination matching, strict SSH host key settings and exit statuses. This is not a substitute for parsing and execution under Windows. The package is a preview until target-specific validation is completed. Do not start unattended work on the strength of these tests alone.

## Reproduce

From this directory:

```bash
bash -n preflight.sh
python3 -B tests/test_preflight.py
```

On Windows with Git and PowerShell 7 installed:

```powershell
python -B tests/test_preflight.py PowerShellPreflight
pwsh -NoProfile -File ./preflight.ps1 -Workspace C:\dev\disposable-checkout
```

Then run the applicable manual acceptance gate in the exact agent context; use a throwaway repo and mock or explicitly authorized read-only endpoints. The tests do not alter real remote repositories or run destructive negative tests.
