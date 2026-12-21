"""Usage: python3 prepare_lookup.py flows_minimal.csv > mh_triage_8a05c669.csv"""
import csv
import sys

def label(table, key):
    return table.setdefault(key, len(table) + 1)

tuples, signatures, bodies = {}, {}, {}
out = csv.writer(sys.stdout)
out.writerow(["event_utc", "kind", "priority", "tuple_id", "rule_id", "body_id"])
with open(sys.argv[1], encoding="utf-8", newline="") as source:
    for row in csv.DictReader(source):
        when = row["_ts_utc"]
        kind = row["event_type"]
        if kind != "alert":
            out.writerow([when, kind, "", "", "", ""])
            continue
        key = tuple(row[k] for k in ("src_ip", "src_port", "dest_ip", "dest_port", "proto"))
        signature = row.pop("alert.signature")
        if not all(key) or not signature:
            raise ValueError("Missing tuple or signature")
        out.writerow([when, kind, row["alert.severity"], label(tuples, key),
                      label(signatures, signature), label(bodies, tuple(row.values()))])
