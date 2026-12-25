# DetectForge rule-metadata validation (offline study extension)

This independent extension adds a multi-rule, offline validation exercise to the existing Attack, Detect, Respond home lab. The original T1046 live evidence and existing validator are unaffected.

**Status:** four offline tests passed. All fixture alert records are synthetic. No new attacks, live alerts or coverage measurements are claimed.

## Foundation and attribution

[DetectForge by Prateek Pulastya](https://github.com/Prateek-Pulastya/soc-detection-lab), pinned at [ed0686d2a28746184e3b8c1e131593112d00f025](https://github.com/Prateek-Pulastya/soc-detection-lab/tree/ed0686d2a28746184e3b8c1e131593112d00f025). The original MIT licence is preserved in [upstream/LICENSE](upstream/LICENSE). [upstream/local_rules.xml](upstream/local_rules.xml) is an unmodified copy of the upstream rule definitions and is read solely as a rule metadata catalogue. No original screenshots, incident reports or live detection statistics are used as this project's evidence.

## What the extension does

The Python utility extracts rule IDs, level and ATT&CK technique mappings from the XML and verifies exported Wazuh alert metadata. It checks agent name, rule ID, level, technique mappings, malformed records and duplicates. It neither runs an attack nor deploys rules to a SIEM.

```mermaid
flowchart LR
    XML[Attributed Wazuh XML catalogue] --> V[Offline Python validator]
    J[Synthetic alert fixture] --> V
    V --> M[Unique matches]
    V --> R[Rejected records]
```

## Run locally

From this directory, using Python 3.12:

```powershell
python -m unittest discover -s tests -v
python validate_alerts.py examples/alerts.synthetic.json --agent lab-win11
```

Two unique synthetic alert records match the metadata in a catalogue containing 12 rule entries. That is not a live detection coverage rate. A mismatch returns a nonzero exit status. The actual test transcript is in [TEST-RESULTS.md](TEST-RESULTS.md).

## Next steps

- Compare the existing lab's own rules against sanitised alert exports.
- Resolve rule ID collisions before any future rule import.
- Document benign baselines, false positives and verified live signals separately.

Initial extension and tests prepared with AI assistance for portfolio owner [Stewart Ayim](https://github.com/ayimstewart). The original project's work and its evidence remain credited to its author.
