import argparse, csv, importlib.util, json, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).parent

def collect():
    results = []
    for path in sorted(ROOT.glob("*/main.py")):
        spec = importlib.util.spec_from_file_location(path.parent.name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        rows = json.loads(path.with_name("sample.json").read_text())
        results.extend(dict(project=path.parent.name, **row) for row in module.report(rows))
    return results

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="reports")
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        for test in sorted(ROOT.glob("*/test_main.py")):
            subprocess.run([sys.executable, str(test)], check=True)
    rows = collect()
    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    (output / "findings.json").write_text(json.dumps(rows, indent=2))
    with (output / "findings.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["project", "id", "findings"])
        writer.writeheader()
        writer.writerows(dict(row, findings="; ".join(row["findings"])) for row in rows)
    print(f"Reported {len(rows)} synthetic records across {len(set(r['project'] for r in rows))} projects")

if __name__ == "__main__":
    main()
