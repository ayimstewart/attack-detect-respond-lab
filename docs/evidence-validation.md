# Reproducible alert validation

The existing scenario documents a live T1046 detection. This new utility provides a separate offline field-validation exercise. The example fixture is synthetic, not a real alert export.

Run from the repository root:
```sh
python -m unittest discover -s tests
python tools/validate_alerts.py examples/synthetic-alert.json --rule 100103 --technique T1046 --agent synthetic-endpoint
```
The utility verifies the rule, technique, agent and minimum alert severity. A match is not proof that a new attack occurred. Correlate actual timestamps, authorised exercise logs and original screenshots. Do not upload unsanitised alert exports or secrets. Exit code 0 means matching fields, 1 means no matching alert, 2 means invalid input.

## Proposed next scenarios
| Technique | Benign local test objective | Evidence to collect |
|---|---|---|
| T1110 | Controlled authentication-failure events | Relevant alert and event timeline |
| T1059 | Harmless tagged shell activity | Process telemetry and rule match |
| T1136 | Authorised test account lifecycle | Account-management events and cleanup verification |
| T1053 | Harmless documented scheduled task lifecycle | Task creation and deletion telemetry |

These scenarios are planned, not verified. Use only personal isolated lab systems.

## Code review and AI assistance

Maintainer: Stewart Ayim. OpenAI Codex was used to implement and review this validator. The follow-up review found that out-of-range alert levels could pass the minimum-severity check, blank exports were treated as no-match, and malformed CLI identifiers were accepted. The review tightened these validation boundaries and added regression tests. Fifteen offline Python tests passed; no live Wazuh deployment or new detection was verified in this review.
