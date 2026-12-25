import unittest
from validate_alerts import ROOT, evaluate, rule_catalog


class ValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = rule_catalog(ROOT / "upstream/local_rules.xml")

    def alert(self, agent="lab-win11", level=12, technique="T1059.001"):
        return {"agent": {"name": agent}, "rule": {"id": "100201", "level": level, "mitre": {"id": [technique]}}}

    def test_catalog(self):
        self.assertEqual(self.catalog["100201"], (12, {"T1059.001"}))

    def test_duplicate_counts_once(self):
        result = evaluate([self.alert(), self.alert()], self.catalog, "lab-win11")
        self.assertEqual(result["unique_rules_matched"], 1)
        self.assertEqual(result["rejected_records"], 0)

    def test_wrong_agent_level_and_technique(self):
        result = evaluate([self.alert(agent="other"), self.alert(level=5), self.alert(technique="T9999")], self.catalog, "lab-win11")
        self.assertEqual(result["unique_rules_matched"], 0)
        self.assertEqual(result["rejected_records"], 3)

    def test_malformed_rejected(self):
        result = evaluate([None, {}, {"_source":[]}, {"rule":{"id":100201}}], self.catalog, "lab-win11")
        self.assertEqual(result["rejected_records"], 4)
