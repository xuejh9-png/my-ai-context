"""Full streaming transaction audit. Outputs candidate history, never a policy model.
All raw records and customer profiles stay in --cache-dir, outside Git.
The file must be sorted by client_id: verified in every chunk, otherwise abort.
"""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
from collections import Counter
import numpy as np
import pandas as pd


def run(raw, cache, out, chunksize):
    out.mkdir(parents=True,exist_ok=True);cache.mkdir(parents=True,exist_ok=True)
    path=raw/'purchases.csv.gz';md5=hashlib.md5();sha=hashlib.sha256()
    with path.open('rb') as f:
        while b:=f.read(1024*1024):md5.update(b);sha.update(b)
    assert md5.hexdigest()=='48d2de13428e24e8b61d66fef02957a8','purchases_md5'
    columns=['client_id','transaction_id','transaction_datetime','regular_points_received',
             'express_points_received','regular_points_spent','express_points_spent',
             'purchase_sum','store_id','product_id','product_quantity','trn_sum_from_iss','trn_sum_from_red']
    totals=Counter();nulls=Counter();months=Counter();profiles=[];carry=None;last=None;lo=None;hi=None
    def consume(d):
        if d.empty:return
        tx=d.groupby(['client_id','transaction_id'],sort=False).agg(
            amount_min=('purchase_sum','min'),amount_max=('purchase_sum','max'),
            time_min=('transaction_datetime','min'),time_max=('transaction_datetime','max'),
            stores=('store_id','nunique'),lines=('client_id','size'))
        bad_amount=(tx.amount_max-tx.amount_min).abs()>1e-6
        totals['transactions']+=len(tx);totals['transactions_amount_conflict']+=int(bad_amount.sum())
        totals['transactions_time_conflict']+=int(tx.time_min.ne(tx.time_max).sum())
        totals['transactions_multiple_stores']+=int(tx.stores.gt(1).sum())
        totals['transactions_multi_line']+=int(tx.lines.gt(1).sum())
        tx['amount_conflict']=bad_amount.astype(int)
        pp=tx.groupby(level='client_id',sort=False).agg(
            n_transactions=('lines','size'),n_product_rows=('lines','sum'),
            history_spend_min=('amount_min','sum'),history_spend_max=('amount_max','sum'),
            first_purchase=('time_min','min'),last_purchase=('time_max','max'),
            amount_conflicts=('amount_conflict','sum'))
        profiles.append(pp)
    for i,d in enumerate(pd.read_csv(path,chunksize=chunksize,dtype={c:'str' for c in ['client_id','transaction_id','store_id','product_id','transaction_datetime']})):
        assert list(d)==columns,'schema'
        assert d.client_id.notna().all() and d.client_id.is_monotonic_increasing,'client_id_order_or_null'
        assert d.transaction_id.notna().all(),'transaction_id_null'
        assert last is None or last<=d.client_id.iloc[0],'cross_chunk_client_order'
        last=d.client_id.iloc[-1]
        totals['rows']+=len(d);nulls.update({k:int(v) for k,v in d.isna().sum().items()})
        totals['negative_purchase_sum_rows']+=int(d.purchase_sum.lt(0).sum())
        totals['zero_purchase_sum_rows']+=int(d.purchase_sum.eq(0).sum())
        totals['nonpositive_product_quantity_rows']+=int(d.product_quantity.le(0).sum())
        totals['row_level_purchase_sum']+=float(d.purchase_sum.sum())
        dt=pd.to_datetime(d.transaction_datetime,errors='coerce')
        totals['bad_datetime_rows']+=int(dt.isna().sum())
        assert dt.notna().all(),'unparseable_datetime'
        a,b=d.transaction_datetime.min(),d.transaction_datetime.max()
        lo=a if lo is None else min(a,lo);hi=b if hi is None else max(b,hi)
        months.update({k:int(v) for k,v in d.transaction_datetime.str.slice(0,7).value_counts().items()})
        if carry is not None:d=pd.concat([carry,d],ignore_index=True)
        mask=d.client_id.eq(last);carry=d.loc[mask].copy();consume(d.loc[~mask])
        if i%10==0:print('scanned_rows',totals['rows'],flush=True)
    consume(carry)
    p=pd.concat(profiles)
    assert p.index.is_unique,'profile_client_unique'
    assert int(p.n_product_rows.sum())==totals['rows'],'row_conservation'
    assert int(p.n_transactions.sum())==totals['transactions'],'transaction_conservation'
    assert totals['rows']==45786568,'expected_full_row_count'
    clients=pd.read_csv(raw/'clients.csv.gz',dtype={'client_id':'str'}).set_index('client_id')
    labels=pd.read_csv(raw/'uplift_train.csv.gz',dtype={'client_id':'str'}).set_index('client_id')
    anchor=pd.Timestamp(hi).normalize()+pd.Timedelta(days=1)
    p['recency_to_history_end_days']=(anchor-pd.to_datetime(p.last_purchase)).dt.total_seconds()/86400
    p.to_csv(cache/'candidate_history_profiles.csv.gz',compression='gzip')
    c=clients.join(p,how='left',validate='one_to_one')
    l=labels.join(p,how='left',validate='one_to_one')
    balance=[]
    for col in ['n_transactions','n_product_rows','history_spend_min','recency_to_history_end_days']:
        a,b=[l.loc[l.treatment_flg.eq(t),col].dropna() for t in [0,1]]
        sd=np.sqrt((a.var(ddof=1)+b.var(ddof=1))/2)
        balance.append({'feature':col,'mean_control':a.mean(),'mean_treated':b.mean(),
                        'smd':float((b.mean()-a.mean())/sd) if sd else 0.,
                        'timing_status':'OFFICIAL_DESCRIBES_PRE_SMS; exact_cutoff_unverified'})
    pd.DataFrame(balance).to_csv(out/'history_candidate_balance.csv',index=False)
    def summary(d):
        cols=['n_transactions','n_product_rows','history_spend_min','recency_to_history_end_days']
        return {'clients':len(d),'with_history':int(d.n_transactions.notna().sum()),
                'quantiles':{col:{str(k):float(v) for k,v in d[col].quantile([0,.25,.5,.75,.99,1]).items()} for col in cols}}
    r={'source':'https://sklift.s3.eu-west-2.amazonaws.com/purchases.csv.gz',
       'bytes':path.stat().st_size,'md5':md5.hexdigest(),'sha256':sha.hexdigest(),
       'columns':columns,'chunksize':chunksize,'totals':dict(totals),'nulls':dict(nulls),
       'monthly_product_rows':dict(sorted(months.items())),'min_datetime':lo,'max_datetime':hi,
       'historical_anchor_only':str(anchor),'unique_history_clients':len(p),
       'history_ids_absent_from_clients':len(p.index.difference(clients.index)),
       'all_clients':summary(c),'labeled_clients':summary(l),
       'dates_after_history_end':{
           'all_first_redeem':int(pd.to_datetime(clients.first_redeem_date).gt(pd.Timestamp(hi)).sum()),
           'labeled_first_redeem':int(pd.to_datetime(clients.loc[labels.index,'first_redeem_date']).gt(pd.Timestamp(hi)).sum())},
       'row_sum_divided_by_transaction_sum':float(totals['row_level_purchase_sum']/p.history_spend_min.sum()),
       'construction':'Composite key (client_id,transaction_id); sum transaction amount once, not per-product-row. Min/max bounds retained for conflicting transaction amounts.',
       'limitations':['Exact SMS date, assignment protocol and outcome window unknown',
                      'Profiles are candidate history; recency anchor is NOT verified SMS date',
                      'No global transaction-ID collision audit across customers',
                      'No full-row/product duplicate identification or automatic deletion',
                      'No outcome or policy model trained'],
       'checks_passed':['md5','schema','nonnull_and_monotone_client_id','nonnull_transaction_id',
                        'datetime_parse','unique_profile_id','row_conservation','transaction_conservation','full_row_count']}
    (out/'purchases_audit.json').write_text(json.dumps(r,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:r[k] for k in ['totals','min_datetime','max_datetime','unique_history_clients','dates_after_history_end','row_sum_divided_by_transaction_sum']},indent=2),flush=True)
    print('PASS 9 full transaction audit checks; causal identification remains BLOCKED',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--raw-dir',type=Path,required=True);p.add_argument('--cache-dir',type=Path,required=True);p.add_argument('--out-dir',type=Path,required=True);p.add_argument('--chunksize',type=int,default=500000)
    a=p.parse_args();run(a.raw_dir,a.cache_dir,a.out_dir,a.chunksize)
