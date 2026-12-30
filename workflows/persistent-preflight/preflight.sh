#!/usr/bin/env bash
# Read-only capability probe. Run in the agent's exact environment.
set -u
export LC_ALL=C
export GIT_OPTIONAL_LOCKS=0 GIT_TERMINAL_PROMPT=0 GCM_INTERACTIVE=never
workspace=. remote= ssh_target= network=0
tools=(git codex)
fail=0
emit() { printf '%s\t%s\t%s\n' "$1" "$2" "$3"; [[ $2 != FAIL ]] || fail=1; }
usage() { echo 'Usage: preflight.sh [--workspace DIR] [--tool NAME] [--network --remote EXACT_URL] [--ssh USER@HOST]' ; }
while (($#)); do
  case "$1" in
    --help) usage; exit 0 ;;
    --network) network=1; shift ;;
    --workspace|--tool|--remote|--ssh)
      if (($# < 2)) || [[ -z $2 || $2 == --* ]]; then usage >&2; exit 2; fi
      case "$1" in
        --workspace) workspace=$2 ;;
        --tool) [[ $2 =~ ^[a-zA-Z0-9][a-zA-Z0-9_.+-]*$ ]] || exit 2; tools+=("$2") ;;
        --remote) remote=$2 ;;
        --ssh) ssh_target=$2 ;;
      esac; shift 2 ;;
    *) usage >&2; exit 2 ;;
  esac
done
if [[ -n $ssh_target && ! $ssh_target =~ ^[a-zA-Z0-9_][a-zA-Z0-9_.-]*@[a-zA-Z0-9][a-zA-Z0-9.-]*$ ]]; then
  echo 'Invalid SSH target; use user@host.' >&2; exit 2
fi
# Only explicit HTTPS or scp-style SSH Git remote, without embedded credentials.
if [[ -n $remote && ! $remote =~ ^https://[a-zA-Z0-9.-]+/[a-zA-Z0-9_./-]+$ && ! $remote =~ ^[a-zA-Z0-9_]+@[a-zA-Z0-9.-]+:[a-zA-Z0-9_./-]+$ ]]; then
  echo 'Invalid remote; use credential-free HTTPS or user@host:path.' >&2; exit 2
fi
if ((network)) && [[ -z $remote && -z $ssh_target ]]; then echo 'Specify an approved remote or SSH target.' >&2; exit 2; fi
printf 'CHECK\tSTATUS\tEVIDENCE\n'
if [[ $(id -u) == 0 ]]; then emit identity FAIL 'root account'; else emit identity PASS 'non-root; sudo rights unverified'; fi
if cd -P -- "$workspace" 2>/dev/null && [[ -r . && -x . ]]; then
  emit workspace-read PASS 'directory readable/searchable'
  if [[ -w . ]]; then emit workspace-write UNVERIFIED 'mode permits write; no write attempted'; else emit workspace-write FAIL 'directory not writable'; fi
else
  emit workspace-read FAIL 'workspace missing or inaccessible'
  exit 1
fi
for name in "${tools[@]}"; do
  if type -P "$name" >/dev/null; then emit "tool:$name" PASS 'executable found; behavior unverified'; else emit "tool:$name" FAIL 'executable unavailable'; fi
done
if git rev-parse --is-inside-work-tree 2>/dev/null | grep -qx true; then
  emit git-worktree PASS 'Git worktree detected'
  if git symbolic-ref -q HEAD >/dev/null 2>&1; then emit git-branch PASS 'attached branch; policy unverified'; else emit git-branch FAIL 'detached HEAD'; fi
  if [[ -n $remote ]]; then
    actual=$(git remote get-url --all origin 2>/dev/null) || actual=''
    if [[ $actual == "$remote" ]]; then emit git-origin PASS 'effective origin matches approved URL'; else emit git-origin FAIL 'origin missing or differs'; fi
  else emit git-origin UNVERIFIED 'no approved URL supplied'; actual=''; fi
else emit git-worktree FAIL 'not a Git worktree'; actual=''; fi
if ((network)); then
  if ! type -P timeout >/dev/null; then emit network FAIL 'GNU timeout required for network probes'
  else
    if [[ -n $remote && $actual == "$remote" ]]; then
      if timeout -k 2s 20s env GIT_SSH_COMMAND='ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ConnectTimeout=8 -o ClearAllForwardings=yes' git -c credential.interactive=false ls-remote --exit-code origin HEAD </dev/null >/dev/null 2>&1; then
        emit git-read PASS 'remote HEAD reachable; write rights unverified'
      else emit git-read FAIL 'remote HEAD probe failed or timed out'; fi
    elif [[ -n $remote ]]; then emit git-read FAIL 'origin mismatch; no request made'
    else emit git-read 'NOT REQUIRED' 'no remote specified'; fi
    if [[ -n $ssh_target ]]; then
      if timeout -k 2s 20s ssh -T -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ConnectTimeout=8 -o ClearAllForwardings=yes -o ForwardAgent=no -o ForwardX11=no "$ssh_target" true </dev/null >/dev/null 2>&1; then
        emit ssh PASS 'authenticated and executed true; privileges unverified'
      else emit ssh FAIL 'SSH failed or timed out'; fi
    else emit ssh 'NOT REQUIRED' 'no SSH target specified'; fi
  fi
else
  emit git-read UNVERIFIED 'network probes disabled'
  emit ssh UNVERIFIED 'network probes disabled'
fi
for check in sandbox app-permissions credential-scope restricted-paths egress-policy git-write recovery budget; do
  emit "$check" UNVERIFIED 'independent human evidence required'
done
if ((fail)); then emit readiness FAIL 'NO-GO: resolve failures'; exit 1; fi
emit readiness UNVERIFIED 'NO-GO pending independent checks'
exit 0
