# Dedicated Hyper-V guest for unattended Codex

Practical baseline for Windows 11 Pro hosts. See Microsoft [checkpoint guidance](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/checkpoints) and [device redirection guidance](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/enhanced-session-mode).

## Provision (operator only)

1. Verify hardware virtualization and Hyper-V availability; enable Hyper-V through Windows Features if installed OS, policy and hardware support it (requires privilege and may require reboot).
2. Create a Generation 2 VM in Hyper-V Manager. Suggested initial resources: 4–8 vCPU, 8–16 GB RAM, 60–100 GB dynamic disk; adjust for workloads and host capacity. Install supported Linux for cross-platform work or licensed Windows guest for Windows-specific testing. Patch before use.
3. Create a standard development account without unrestricted sudo/local admin. Install Codex CLI and project tooling as the operator. Keep host administrator and default personal browser sessions out of guest.
4. Use Basic Session Mode where feasible. Disable shared host drives, clipboard, device redirection, guest file-copy integration and unnecessary RDP redirection; verify settings and guest visibility. Do not mount host disks or expose host management interfaces.
5. Use a dedicated virtual network with guest egress controlled by an independent firewall/proxy. Default Switch/NAT alone is not an allowlist; block access to host/LAN, management, metadata and production endpoints unless specifically authorized. An internal or private switch alone may not supply required Internet access; design routing explicitly. Allow necessary OpenAI endpoints and approved Git/application destinations only.
6. Create a fresh project clone with narrowly scoped, time-limited Git credentials. Avoid inherited agent forwarding, SSH keys, personal Drive/email/browser tokens. Configure managed Codex limits if available; test inside the guest.
7. After patching and configuring the guest, take a production checkpoint where supported, and maintain an independent backup/export of valuable inputs outside the VM.

## Optional host-side inspection (human PowerShell)

```powershell
Get-VM -Name 'CodexDev'
Get-VMNetworkAdapter -VMName 'CodexDev'
Get-VMIntegrationService -VMName 'CodexDev'
Get-VMCheckpoint -VMName 'CodexDev'
```

These inspect VM configuration, not actual network isolation. Review VMConnect Local Resources and any RDP policies independently. After verifying the VM name, the host operator can choose ProductionOnly and create a baseline checkpoint in Hyper-V Manager; no host modification should be delegated to the agent.

## Validate and recover

Run the preflight from Codex inside the guest, not on the host. Test a synthetic file fixture and restricted network boundary, cancellation, and recovery on disposable data. Keep host-level control of stop/snapshot and egress. Before rollback, preserve reviewed changes and logs, revoke exposed credentials, then use Hyper-V Manager to apply the selected checkpoint only with operator approval. A checkpoint is not a full backup and cannot undo remote Git operations or SSH changes. Never revert a production workload casually.
