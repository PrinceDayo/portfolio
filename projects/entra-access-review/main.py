"""Entra ID access review: offline reference prototype."""
import json
from pathlib import Path

def evaluate(row):
    return ['Review privileged access'] if row['privileged'] and row['inactive_days']>90 else []

def report(rows):
    return [{"id": row["id"], "findings": evaluate(row)} for row in rows]

if __name__ == "__main__":
    rows = json.loads(Path(__file__).with_name("sample.json").read_text())
    print(json.dumps(report(rows), indent=2))
