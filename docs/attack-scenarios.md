# Scenario 1 — Network Service Discovery (T1046)

A controlled scan of the Windows lab endpoint generated blocked TCP connection events (Windows Security event 5157). Wazuh rule 100102 matched the individual events, and rule 100103 raised a level 10 alert when the events met its threshold.

Triage matched the source and timing to the lab exercise. The rule counts blocked connections, so retries to one port can also trigger it. The [exercise write-up](03-scenario-1-port-scan.md) includes the dashboard evidence, tuning decisions and limitations.
