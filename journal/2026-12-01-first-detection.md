# From a blocked connection to a useful security alert

**Stewart Ayim · December 1, 2026**  
**Topics:** Wazuh, Windows event logs, detection engineering  
**Basis:** [Scenario 1 lab write-up](../docs/03-scenario-1-port-scan.md), recorded November 28, 2026.

A firewall can block traffic without giving an analyst a useful explanation of what happened. My first network discovery exercise explored the gap between blocking connections and detecting a pattern worth investigating.

## The exercise

I ran a controlled Nmap scan from my Kali virtual machine against my Windows 11 lab endpoint. Windows Firewall filtered the scanned ports. The detection task was to collect the blocked-connection events in Wazuh and turn repeated activity into an alert.

The existing lab write-up records a successful level 10 alert from custom Wazuh rule `100103`, mapped to MITRE ATT&CK T1046: Network Service Discovery.

## What needed attention

The first challenge was the logging pipeline. Windows Filtering Platform failure auditing needed to be enabled, and an agent exclusion for Security event `5157` needed to be removed so those events could reach Wazuh.

The next challenge was rule matching. The initial custom rule did not fire. As documented in the investigation, placing it beneath the built-in rule already matching these events allowed the custom rule to match.

Finally, the correlation threshold needed to reflect the evidence. The documented validation scan produced six matching events across three destination ports. An eight-event threshold missed that sample; a threshold of five matches from the same source within 120 seconds produced the expected alert.

That is a result for this lab sample, not proof that the threshold is suitable for every environment.

## What the alert actually means

The rule identifies repeated blocked TCP connections. It does not count distinct ports, so repeated attempts against a single service could also trigger it.

During triage, I compared the source address, timing and destination ports with the authorised exercise. The activity matched the lab scan; no containment was needed.

The distinction matters: an alert is a reason to investigate, not a verdict that an attacker has compromised a machine.

## What I am taking forward

- Verify that the required events reach the SIEM before troubleshooting the detection logic.
- Tune against observed evidence and document the sample used.
- Record false-positive possibilities alongside successful results.
- Separate a detection from the analyst's conclusion.

## Next validation

A useful next test is to compare repeated connections to one port with connections to several distinct ports. That would help measure the current rule's limitation and guide a more specific detection.

**Status:** Proposed follow-up; no new test results are claimed in this post.

## Evidence and further reading

The [full technical write-up](../docs/03-scenario-1-port-scan.md) contains the test command, rule identifiers, triage notes and dashboard screenshots. The [threat model](../docs/00-threat-model.md) describes the lab's scope and safety controls.

---

*Editorial note: This post was drafted with AI assistance from the existing lab documentation. It summarises the recorded exercise; it does not represent an additional test.*
