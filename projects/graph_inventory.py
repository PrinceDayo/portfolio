"""Optional read-only Graph inventory. No token persistence; use an authorized test tenant."""
import argparse, json, os, urllib.request, urllib.parse
from pathlib import Path

def inventory(token):
    url = "https://graph.microsoft.com/v1.0/subscribedSkus?$select=skuPartNumber,consumedUnits,prepaidUnits"
    rows = []
    while url:
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme != "https" or parsed.netloc != "graph.microsoft.com":
            raise ValueError("Unexpected pagination host")
        request = urllib.request.Request(url, headers={"Authorization": "Bearer " + token})
        with urllib.request.urlopen(request, timeout=30) as response:
            page = json.load(response)
        rows.extend(page.get("value", []))
        url = page.get("@odata.nextLink")
    return [{"sku": r.get("skuPartNumber"), "used": r.get("consumedUnits"), "enabled": r.get("prepaidUnits", {}).get("enabled")} for r in rows]

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--output", required=True)
    args = p.parse_args()
    token = os.environ.get("GRAPH_ACCESS_TOKEN")
    if not token:
        p.error("An authorized Graph access token is required")
    Path(args.output).write_text(json.dumps(inventory(token), indent=2))
