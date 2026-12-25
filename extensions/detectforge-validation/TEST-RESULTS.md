# Offline validation test results — 2026-12-25

Executed with Python 3.12.16 against synthetic records, not live SIEM alerts.

~~~text
test_catalog (test_validate.ValidatorTests.test_catalog) ... ok
test_duplicate_counts_once (test_validate.ValidatorTests.test_duplicate_counts_once) ... ok
test_malformed_rejected (test_validate.ValidatorTests.test_malformed_rejected) ... ok
test_wrong_agent_level_and_technique (test_validate.ValidatorTests.test_wrong_agent_level_and_technique) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK
{
  "matching_rule_ids": [
    "100201",
    "100211"
  ],
  "unique_rules_matched": 2,
  "catalog_rule_count": 12,
  "rejected_records": 0,
  "meaning": "offline metadata matches only; not proof of live rule firing"
}
~~~
