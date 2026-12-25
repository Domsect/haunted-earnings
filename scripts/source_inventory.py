"""List disclosure sources offline, keeping current and removed records separate."""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit


DATA = Path(__file__).resolve().parents[1] / "data"


def source(citation):
    url = citation.get("source_url")
    if url:
        parsed = urlsplit(url)
        if parsed.scheme in ("http", "https") and parsed.hostname:
            return parsed.hostname, "explicit", url
    accession = citation.get("accession") or ""
    if re.fullmatch(r"[0-9]{10}-[0-9]{2}-[0-9]{6}", accession):
        return "www.sec.gov", "inferred", accession
    return None


def inventory(dataset):
    records = Counter()
    sources = defaultdict(set)
    unattributed = 0
    for ticker in dataset["tickers"]:
        for finding in ticker["findings"]:
            groups = set()
            for citation in [finding, *finding.get("supporting_quotes", [])]:
                reference = source(citation)
                if reference:
                    host, basis, identifier = reference
                    groups.add((host, basis))
                    sources[host, basis].add(identifier)
            records.update(groups)
            if not groups:
                unattributed += 1
    return {
        "unattributed_records": unattributed,
        "hosts": [
            {
                "host": host,
                "basis": basis,
                "records": records[host, basis],
                "sources": sorted(sources[host, basis]),
            }
            for host, basis in sorted(records)
        ],
    }


if __name__ == "__main__":
    report = {}
    for name in ("findings", "removed"):
        with (DATA / f"{name}.json").open(encoding="utf-8") as stream:
            report[name] = inventory(json.load(stream))
    print(json.dumps(report, indent=2))
