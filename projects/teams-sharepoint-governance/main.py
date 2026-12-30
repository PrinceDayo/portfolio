"""Teams and SharePoint governance: offline reference prototype."""
import json
from pathlib import Path

def evaluate(row):
    return [k for k,v in {'No owner':row['owners']==0,'Review overdue':row['review_days']>90}.items() if v]

def report(rows):
    return [{"id": row["id"], "findings": evaluate(row)} for row in rows]

if __name__ == "__main__":
    rows = json.loads(Path(__file__).with_name("sample.json").read_text())
    print(json.dumps(report(rows), indent=2))
