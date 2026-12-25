"""Validate offline lab alerts against upstream native Wazuh rule metadata."""
import argparse
import json
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent


def rule_catalog(path):
    root = ET.parse(path).getroot()
    rules = {}
    for rule in root.iter("rule"):
        techniques = {n.text for n in rule.findall("./mitre/id") if n.text}
        if not techniques:
            continue
        key = rule.attrib["id"]
        if key in rules:
            raise ValueError(f"duplicate rule {key}")
        rules[key] = (int(rule.attrib["level"]), techniques)
    return rules


def evaluate(alerts, catalog, agent):
    if not isinstance(alerts, list):
        raise ValueError("expected a JSON array of alert records")
    matched = set()
    rejected = 0
    for event in alerts:
        try:
            if not isinstance(event, dict):
                raise ValueError("invalid event")
            event = event.get("_source", event)
            rule = event["rule"]
            rule_id = str(rule["id"])
            level = rule["level"]
            techniques = rule["mitre"]["id"]
            expected = catalog[rule_id]
            if (event["agent"]["name"] != agent or type(level) is not int
                    or level < expected[0] or not isinstance(techniques, list)
                    or not all(isinstance(t, str) for t in techniques)
                    or not expected[1].issubset(techniques)):
                raise ValueError("alert metadata mismatch")
        except (KeyError, TypeError, ValueError, AttributeError):
            rejected += 1
            continue
        matched.add(rule_id)
    return {
        "matching_rule_ids": sorted(matched),
        "unique_rules_matched": len(matched),
        "catalog_rule_count": len(catalog),
        "rejected_records": rejected,
        "meaning": "offline metadata matches only; not proof of live rule firing",
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("alerts", type=Path)
    p.add_argument("--agent", required=True)
    p.add_argument("--rules", type=Path, default=ROOT / "upstream/local_rules.xml")
    args = p.parse_args()
    try:
        catalog = rule_catalog(args.rules)
        result = evaluate(json.loads(args.alerts.read_text()), catalog, args.agent)
    except (OSError, ValueError, ET.ParseError, KeyError) as exc:
        p.exit(2, f"Invalid input: {exc}\n")
    print(json.dumps(result, indent=2))
    return 1 if result["rejected_records"] or not result["unique_rules_matched"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
