# Attack scenarios and detection plan

Each exercise in this lab maps to a technique in [MITRE ATT&CK](https://attack.mitre.org/). For each one I plan the attack, decide which log should catch it, and then check whether Wazuh actually alerts. A scenario only moves to **Detected** after it has been run and the alert shows up with evidence.

| # | Scenario | ATT&CK technique | Tool (from Kali) | Expected evidence on the victim | Status |
|---|---|---|---|---|---|
| 1 | Network service scan | [T1046](https://attack.mitre.org/techniques/T1046/) Network Service Discovery | Nmap | Security 5157 (connection blocked by the firewall) | **Detected and documented**, custom rule 100103 ([write-up](03-scenario-1-port-scan.md)) |
| 2 | Password guessing against SMB | [T1110.001](https://attack.mitre.org/techniques/T1110/001/) Brute Force: Password Guessing | Hydra | Repeated failed logons, Security 4625 (logon type 3) | Planned |
| 3 | Login with a guessed password | [T1078](https://attack.mitre.org/techniques/T1078/) Valid Accounts | NetExec | Successful logon 4624 after failed logons | Planned |
| 4 | Remote PowerShell command | [T1059.001](https://attack.mitre.org/techniques/T1059/001/) Command and Scripting Interpreter: PowerShell | Evil-WinRM | Sysmon Event ID 1 and PowerShell Script Block Logging Event ID 4104 | Planned |
| 5 | Backdoor local account | [T1136.001](https://attack.mitre.org/techniques/T1136/001/) Create Account: Local Account | `net user` over the remote session | Security 4720 and 4732 | Planned |
| 6 | Scheduled task persistence | [T1053.005](https://attack.mitre.org/techniques/T1053/005/) Scheduled Task | `schtasks` over the remote session | Security 4698 and Sysmon Event ID 1 | Planned |
| 7 | Covering tracks | [T1070.001](https://attack.mitre.org/techniques/T1070/001/) Clear Windows Event Logs | `wevtutil cl` | Security 1102; SIEM copy survives | Planned |

## Completed portfolio demonstration

Scenario 1 demonstrates the full defensive cycle:

1. A controlled Nmap scan was run from Kali against the single Windows victim IP.
2. Windows Filtering Platform events were collected by the Wazuh agent.
3. Custom Wazuh rules 100102 and 100103 identified the blocked-connection pattern.
4. The alert was verified in the manager log and dashboard.
5. The activity was triaged as expected lab activity, with no containment required.

See [03-scenario-1-port-scan.md](03-scenario-1-port-scan.md) for the evidence and limitations.

## Future expansion procedure

If this lab is expanded later, each scenario should receive its own write-up:

1. Take a VM snapshot and verify the single target IP.
2. Record the exact command and timestamp.
3. Capture the Wazuh alert and raw Windows event.
4. Apply the incident-response workflow in [workflows.md](workflows.md).
5. Restore the snapshot and document any detection tuning.

## Current prerequisites

- [x] Windows 11 victim built, with Sysmon and the Wazuh agent installed
- [x] Filtering Platform Connection auditing turned on for Scenario 1
- [ ] Advanced audit policy for future logon, account-management, and scheduled-task exercises
- [ ] PowerShell Script Block Logging for future PowerShell exercises
- [x] Attack path set up: Kali reaches the victim over home Wi-Fi while Wazuh stays on ADR-Lab (see [threat model](00-threat-model.md))

The project remains in progress. The unchecked prerequisites must be completed before the remaining scenarios can be marked detected.
