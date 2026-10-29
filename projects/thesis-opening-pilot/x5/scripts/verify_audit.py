"""Independent stdlib CSV counts and formula checks against the audit outputs."""
import argparse
import csv
import gzip
import json
import math
from collections import Counter
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('--raw-dir',type=Path,required=True)
p.add_argument('--results',type=Path,required=True)
a=p.parse_args()
r=json.loads((a.results/'audit.json').read_text())
counts=Counter(); events=Counter(); ids=set()
with gzip.open(a.raw_dir/'uplift_train.csv.gz','rt',newline='') as f:
    for row in csv.DictReader(f):
        assert row['client_id'] not in ids
        ids.add(row['client_id']); t=int(row['treatment_flg']); y=int(row['target'])
        assert t in (0,1) and y in (0,1)
        counts[t]+=1; events[t]+=y
with (a.results/'groups.csv').open() as f:
    for row in csv.DictReader(f):
        t=int(row['treatment_flg'])
        assert counts[t]==int(row['n']) and events[t]==int(row['purchases'])
        assert math.isclose(events[t]/counts[t],float(row['rate']),abs_tol=1e-14)
client_ids=set()
with gzip.open(a.raw_dir/'clients.csv.gz','rt',newline='') as f:
    for row in csv.DictReader(f):
        assert row['client_id'] not in client_ids
        client_ids.add(row['client_id'])
assert ids<=client_ids
p0,p1=[events[t]/counts[t] for t in (0,1)]
se=math.sqrt(sum(p*(1-p)/counts[t] for t,p in [(0,p0),(1,p1)]))
assert math.isclose(p1-p0,r['descriptive_purchase_difference']['difference'],abs_tol=1e-14)
assert math.isclose(se,r['descriptive_purchase_difference']['se'],abs_tol=1e-14)
assert all(c['pass'] for c in r['checks'])
print('PASS independent csv.DictReader: unique IDs, group counts, event counts, join coverage, rates, difference and SE')
print('labeled=%d clients=%d purchases=%d'%(len(ids),len(client_ids),sum(events.values())))
