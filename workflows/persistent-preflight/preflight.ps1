#Requires -Version 7.0
[CmdletBinding()]
param(
    [string]$Workspace = '.',
    [string[]]$Tool = @(),
    [string]$Remote = '',
    [string]$SshTarget = '',
    [switch]$Network
)
$ErrorActionPreference = 'Stop'
$script:Failed = $false
function Emit([string]$Check, [string]$Status, [string]$Evidence) {
    Write-Output ("{0}`t{1}`t{2}" -f $Check, $Status, $Evidence)
    if ($Status -eq 'FAIL') { $script:Failed = $true }
}
# Capture output without displaying native stderr, including possible sensitive URLs.
function Invoke-Probe([string]$Name, [string[]]$Arguments, [int]$Seconds = 20) {
    $proc = $null
    try {
        $exe = Get-Command $Name -CommandType Application -ErrorAction Stop | Select-Object -First 1
        # PowerShell can resolve .cmd launchers, but this function only runs native executables.
        $info = [System.Diagnostics.ProcessStartInfo]::new()
        $info.FileName = $exe.Source
        $info.WorkingDirectory = (Get-Location).ProviderPath
        $info.UseShellExecute = $false
        $info.RedirectStandardInput = $true
        $info.RedirectStandardOutput = $true
        $info.RedirectStandardError = $true
        foreach ($arg in $Arguments) { $info.ArgumentList.Add($arg) }
        $info.Environment['GIT_OPTIONAL_LOCKS'] = '0'
        $info.Environment['GIT_TERMINAL_PROMPT'] = '0'
        $info.Environment['GCM_INTERACTIVE'] = 'never'
        $info.Environment['GIT_SSH_COMMAND'] = 'ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o UpdateHostKeys=no -o ConnectTimeout=8 -o ClearAllForwardings=yes'
        $proc = [System.Diagnostics.Process]::Start($info)
        $proc.StandardInput.Close()
        $stdout = $proc.StandardOutput.ReadToEndAsync()
        $stderr = $proc.StandardError.ReadToEndAsync()
        if (-not $proc.WaitForExit($Seconds * 1000)) {
            $proc.Kill($true)
            return @{ Ok = $false; Out = '' }
        }
        if (-not $stdout.Wait(1000) -or -not $stderr.Wait(1000)) { return @{ Ok = $false; Out = '' } }
        return @{ Ok = ($proc.ExitCode -eq 0); Out = $stdout.Result.TrimEnd() }
    } catch { return @{ Ok = $false; Out = '' } }
    finally { if ($null -ne $proc) { $proc.Dispose() } }
}
if ($SshTarget -and $SshTarget -cnotmatch '^[a-zA-Z0-9_][a-zA-Z0-9_.-]*@[a-zA-Z0-9][a-zA-Z0-9.-]*$') { Write-Error 'Invalid SSH target.' -ErrorAction Continue; exit 2 }
if ($Remote -and $Remote -cnotmatch '^https://[a-zA-Z0-9.-]+/[a-zA-Z0-9_./-]+$' -and $Remote -cnotmatch '^[a-zA-Z0-9_]+@[a-zA-Z0-9.-]+:[a-zA-Z0-9_./-]+$') { Write-Error 'Invalid credential-free remote.' -ErrorAction Continue; exit 2 }
if ($Network -and -not ($Remote -or $SshTarget)) { Write-Error 'Specify an approved remote or SSH target.' -ErrorAction Continue; exit 2 }
foreach ($name in $Tool) {
    if ($name -cnotmatch '^[a-zA-Z0-9][a-zA-Z0-9_.+-]*$') { Write-Error 'Invalid tool name.' -ErrorAction Continue; exit 2 }
}
Write-Output "CHECK`tSTATUS`tEVIDENCE"
if ($IsWindows) {
    $identity = [Security.Principal.WindowsIdentity]::GetCurrent()
    $principal = [Security.Principal.WindowsPrincipal]::new($identity)
    if ($principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) { Emit identity FAIL 'elevated administrator token' }
    else { Emit identity PASS 'not elevated; account rights unverified' }
} else {
    $uid = Invoke-Probe id @('-u')
    if (-not $uid.Ok) { Emit identity UNVERIFIED 'UID unavailable' }
    elseif ($uid.Out -eq '0') { Emit identity FAIL 'root account' }
    else { Emit identity PASS 'non-root; sudo rights unverified' }
}
try {
    Push-Location -LiteralPath $Workspace
} catch { Emit workspace-read FAIL 'workspace inaccessible'; exit 1 }
try {
    if ((Get-Location).Provider.Name -ne 'FileSystem') { Emit workspace-read FAIL 'not a filesystem path'; exit 1 }
    try {
        $null = Get-ChildItem -LiteralPath . -Force -ErrorAction Stop | Select-Object -First 1
        Emit workspace-read PASS 'directory listing accessible'
    } catch { Emit workspace-read FAIL 'directory listing inaccessible' }
    Emit workspace-write UNVERIFIED 'no write attempted'
    foreach ($name in (@('git','codex') + $Tool)) {
        if (Get-Command $name -CommandType Application -ErrorAction SilentlyContinue) { Emit "tool:$name" PASS 'executable found; behavior unverified' }
        else { Emit "tool:$name" FAIL 'executable unavailable' }
    }
    $actual = ''
    $worktree = Invoke-Probe git @('rev-parse','--is-inside-work-tree')
    if ($worktree.Ok -and $worktree.Out -eq 'true') {
        Emit git-worktree PASS 'Git worktree detected'
        $branch = Invoke-Probe git @('symbolic-ref','-q','HEAD')
        if ($branch.Ok) { Emit git-branch PASS 'attached branch; policy unverified' }
        else { Emit git-branch FAIL 'detached HEAD or unavailable' }
        if ($Remote) {
            $origin = Invoke-Probe git @('remote','get-url','--all','origin')
            if ($origin.Ok -and $origin.Out -ceq $Remote) { $actual = $Remote; Emit git-origin PASS 'effective origin matches approved URL' }
            else { Emit git-origin FAIL 'origin missing or differs' }
        } else { Emit git-origin UNVERIFIED 'no approved URL supplied' }
    } else { Emit git-worktree FAIL 'not a Git worktree' }
    if ($Network) {
        if ($Remote -and $actual -ceq $Remote) {
            $probe = Invoke-Probe git @('-c','credential.interactive=false','ls-remote','--exit-code','origin','HEAD')
            if ($probe.Ok) { Emit git-read PASS 'remote HEAD reachable; write rights unverified' }
            else { Emit git-read FAIL 'remote HEAD probe failed or timed out' }
        } elseif ($Remote) { Emit git-read FAIL 'origin mismatch; no request made' }
        else { Emit git-read 'NOT REQUIRED' 'no remote specified' }
        if ($SshTarget) {
            $probe = Invoke-Probe ssh @('-T','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','UpdateHostKeys=no','-o','ConnectTimeout=8','-o','ClearAllForwardings=yes','-o','ForwardAgent=no','-o','ForwardX11=no',$SshTarget,'true')
            if ($probe.Ok) { Emit ssh PASS 'authenticated and executed true; privileges unverified' }
            else { Emit ssh FAIL 'SSH failed or timed out' }
        } else { Emit ssh 'NOT REQUIRED' 'no SSH target specified' }
    } else {
        Emit git-read UNVERIFIED 'network probes disabled'
        Emit ssh UNVERIFIED 'network probes disabled'
    }
    foreach ($check in @('sandbox','app-permissions','credential-scope','restricted-paths','egress-policy','git-write','recovery','budget')) {
        Emit $check UNVERIFIED 'independent human evidence required'
    }
    if ($script:Failed) { Emit readiness FAIL 'NO-GO: resolve failures'; exit 1 }
    Emit readiness UNVERIFIED 'NO-GO pending independent checks'
    exit 0
} finally { Pop-Location }
