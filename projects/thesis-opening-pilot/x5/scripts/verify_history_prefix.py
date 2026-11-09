"""Independent CSV-prefix aggregation, including complete clients across chunk boundaries.
This is a PREFIX check, not an independent full-file transaction audit.
"""
import argparse,csv,gzip,math
from pathlib import Path
import pandas as pd

p=argparse.ArgumentParser();p.add_argument('--raw-dir',type=Path,required=True);p.add_argument('--cache-dir',type=Path,required=True);p.add_argument('--limit',type=int,default=1100000)
a=p.parse_args();clients={};n=0;last=None
with gzip.open(a.raw_dir/'purchases.csv.gz','rt',newline='') as f:
    for row in csv.DictReader(f):
        if n>=a.limit:break
        cid=row['client_id'];last=cid;n+=1
        z=clients.setdefault(cid,{'rows':0,'tx':{}});z['rows']+=1
        amount=float(row['purchase_sum'])
        bounds=z['tx'].setdefault(row['transaction_id'],[amount,amount])
        bounds[0]=min(bounds[0],amount);bounds[1]=max(bounds[1],amount)
# Final customer's record may be incomplete; explicitly exclude that customer.
clients.pop(last)
df=pd.read_csv(a.cache_dir/'candidate_history_profiles.csv.gz',dtype={'client_id':'str'}).set_index('client_id')
for cid,z in clients.items():
    r=df.loc[cid]
    assert int(r.n_product_rows)==z['rows']
    assert int(r.n_transactions)==len(z['tx'])
    for name,k in [('history_spend_min',0),('history_spend_max',1)]:
        expected=math.fsum(v[k] for v in z['tx'].values())
        assert math.isclose(expected,float(r[name]),rel_tol=1e-12,abs_tol=1e-7)
print('PASS independent csv.DictReader prefix verification: complete clients=%d, complete product rows=%d, scanned rows=%d'%(len(clients),sum(z['rows'] for z in clients.values()),n))
print('Checked transaction deduplication, row counts and min/max spend sums; final partial customer excluded.')
