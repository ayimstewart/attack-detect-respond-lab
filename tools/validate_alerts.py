"""Validate authorised, sanitised Wazuh alert exports without network access."""
import argparse
import json
import re
from pathlib import Path

def load_alerts(text):
    if not text.strip():
        raise ValueError("Empty alert export; provide JSON or JSON Lines.")
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        data = [json.loads(line) for line in text.splitlines() if line.strip()]
    if isinstance(data, dict):
        data = [data]
    if not isinstance(data, list) or any(not isinstance(item, dict) for item in data):
        raise ValueError("Expected an alert object, array of objects, or JSON Lines.")
    return data

def match(alert, rule_id, technique, agent_name, min_level):
    obj = alert.get("_source", alert)
    if not isinstance(obj, dict):
        return False
    rule = obj.get("rule")
    agent = obj.get("agent")
    if not isinstance(rule, dict) or not isinstance(agent, dict):
        return False
    mitre = rule.get("mitre")
    if not isinstance(mitre, dict):
        return False
    ids = mitre.get("id")
    level = rule.get("level")
    return (
        rule.get("id") is not None and str(rule.get("id")) == rule_id
        and isinstance(ids, list) and technique in ids
        and agent.get("name") == agent_name
        and type(level) is int and min_level <= level <= 16
    )

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("alert_file", type=Path)
    parser.add_argument("--rule", required=True)
    parser.add_argument("--technique", required=True)
    parser.add_argument("--agent", required=True)
    parser.add_argument("--min-level", type=int, default=10)
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]+", args.rule):
        parser.error("Rule ID must contain digits only.")
    if not re.fullmatch(r"T[0-9]{4}(?:\.[0-9]{3})?", args.technique):
        parser.error("Expected a MITRE ATT&CK technique ID, e.g. T1046.")
    if not args.agent.strip():
        parser.error("Agent name must not be blank.")
    if not 0 <= args.min_level <= 16:
        parser.error("Expected a Wazuh level between 0 and 16.")
    try:
        alerts = load_alerts(args.alert_file.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}))
        return 2
    matching = sum(match(a, args.rule, args.technique, args.agent, args.min_level) for a in alerts)
    print(json.dumps({
        "records_checked": len(alerts),
        "matching_records": matching,
        "rule_id": args.rule,
        "technique": args.technique,
        "minimum_level": args.min_level,
        "result": "match" if matching else "no_match",
        "limitation": "Field match only. Correlate timestamps and original exercise evidence."
    }, indent=2))
    return 0 if matching else 1

if __name__ == "__main__":
    raise SystemExit(main())
