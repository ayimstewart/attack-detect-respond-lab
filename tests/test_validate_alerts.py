import unittest
import json
from tools.validate_alerts import load_alerts, match

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.alert = {"rule":{"id":"100103","level":10,"mitre":{"id":["T1046"]}}, "agent":{"name":"synthetic-endpoint"}}
    def matches(self, alert):
        return match(alert, "100103", "T1046", "synthetic-endpoint", 10)
    def test_matches_complete_record(self):
        self.assertTrue(self.matches(self.alert))
    def test_missing_technique_fails(self):
        self.alert["rule"]["mitre"]["id"] = []
        self.assertFalse(self.matches(self.alert))
    def test_wrong_agent_fails(self):
        self.alert["agent"]["name"]="other-endpoint"
        self.assertFalse(self.matches(self.alert))
    def test_level_below_threshold_fails(self):
        self.alert["rule"]["level"]=9
        self.assertFalse(self.matches(self.alert))
    def test_wrong_rule_fails(self):
        self.alert["rule"]["id"]="100000"
        self.assertFalse(self.matches(self.alert))
    def test_invalid_record_fails(self):
        self.assertFalse(self.matches({"rule":None}))
    def test_wrapped_record(self):
        self.assertTrue(self.matches({"_source":self.alert}))
    def test_json_lines(self):
        self.assertEqual(len(load_alerts(json.dumps(self.alert)+"\n"+json.dumps(self.alert))),2)
    def test_non_object_input_rejected(self):
        with self.assertRaises(ValueError):
            load_alerts("[1,2]")
