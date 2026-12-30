"""Infrastructure health reporting: offline reference prototype."""
import json
from pathlib import Path

def evaluate(row):
    return [k for k,v in {'Backup failed':not row['backup_ok'],'Disk capacity warning':row['disk_percent']>=90}.items() if v]

def report(rows):
    return [{"id": row["id"], "findings": evaluate(row)} for row in rows]

if __name__ == "__main__":
    rows = json.loads(Path(__file__).with_name("sample.json").read_text())
    print(json.dumps(report(rows), indent=2))
