"""Review substantiation records for marketing claims; not certification."""
import argparse
import json
from datetime import date
from pathlib import Path

def review(records, claims, today):
    by_id = {}
    for record in records:
        if record["id"] in by_id:
            raise ValueError("duplicate evidence ID")
        by_id[record["id"]] = record
    seen = set()
    out = []
    for claim in claims:
        if claim["id"] in seen:
            raise ValueError("duplicate claim ID")
        seen.add(claim["id"])
        flags = []
        evidence = []
        refs = claim.get("evidence", [])
        if not refs or len(set(refs)) != len(refs):
            flags.append("missing_or_duplicate_evidence")
        for ref in refs:
            record = by_id.get(ref)
            if not record:
                flags.append("missing_record:" + ref)
                continue
            if record["product"] != claim["product"]:
                flags.append("wrong_product:" + ref)
            if record["scope"] != claim["scope"]:
                flags.append("scope_mismatch:" + ref)
            if date.fromisoformat(record["expires"]) < today:
                flags.append("expired:" + ref)
            if not record.get("document_reference") or not record.get("reviewer"):
                flags.append("missing_document_or_reviewer:" + ref)
            if record.get("status") != "reviewed":
                flags.append("not_reviewed:" + ref)
            evidence.append({"id":ref,"document_reference":record.get("document_reference")})
        out.append({"claim":claim["id"],"flags":flags,"evidence":evidence,
                    "status":"needs_evidence" if flags else "ready_for_human_review",
                    "notice":"No origin or regulatory determination is made."})
    return out

def main():
    p=argparse.ArgumentParser()
    p.add_argument("records",type=Path)
    p.add_argument("claims",type=Path)
    p.add_argument("--as-of",required=True,type=date.fromisoformat)
    a=p.parse_args()
    try:
        print(json.dumps(review(json.loads(a.records.read_text()),json.loads(a.claims.read_text()),a.as_of),indent=2))
    except (ValueError,KeyError,TypeError,OSError) as e:
        p.error(str(e))
if __name__=="__main__": main()
