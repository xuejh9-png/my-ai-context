#!/usr/bin/env python3
"""Hillstrom three-arm policy pilot. All results conditional on a real CSV being supplied.

Usage: python hillstrom_pilot.py --csv /path/to/hillstrom.csv --out results
       python hillstrom_pilot.py --download --out results
Requirements: numpy pandas scipy scikit-learn statsmodels requests

Design (predeclared for pilot): 50% train, 50% independent test; stratified by arm;
no hyperparameter tuning on test; policies are evaluated with three-arm AIPW,
using only training-fit outcome regressions and known randomization probabilities.
"""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen

import numpy as np
import pandas as pd
from scipy.stats import chi2, norm
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier

SEED = 20261029
ARMS = ['No E-Mail', 'Mens E-Mail', 'Womens E-Mail']
FIELDS = ['recency','history_segment','history','mens','womens','zip_code','newbie','channel','segment','visit','conversion','spend']
CANDIDATE_URLS = [
 'https://www.minethatdata.com/Kevin_Hillstrom_MineThatData_E-MailAnalytics_DataMiningChallenge_2008.03.20.csv',
 'https://raw.githubusercontent.com/AdityaDabrase/ab-testing-email-marketing/main/data/raw/hillstrom.csv'
]


def get_data(path, download):
    path = Path(path)
    if not path.is_file():
        if not download:
            raise FileNotFoundError(f'CSV not found at {path}. Supply --csv or use --download.')
        path.parent.mkdir(parents=True, exist_ok=True)
        errors=[]
        for url in CANDIDATE_URLS:
            try:
                request=Request(url,headers={'User-Agent':'Mozilla/5.0 research reproducibility'})
                with urlopen(request, timeout=45) as f:
                    content=f.read()
                if len(content)<100_000 or not content.startswith(b'recency,'):
                    raise ValueError('Download is not the expected CSV')
                path.write_bytes(content)
                print('Downloaded from',url)
                break
            except Exception as e:
                errors.append(f'{url}: {e}')
        if not path.exists():
            raise RuntimeError('Download failed. Provide CSV manually.\n'+'\n'.join(errors))
    raw=path.read_bytes()
    data=pd.read_csv(path)
    if list(data.columns)!=FIELDS:
        raise ValueError(f'Unexpected columns: {list(data.columns)}')
    if len(data)!=64000:
        raise ValueError(f'Expected 64000 rows, found {len(data)}')
    if data.isna().any().any():
        raise ValueError('Missing values found; investigate upstream source before proceeding')
    if set(data['segment'])!=set(ARMS):
        raise ValueError('Unexpected treatment arms')
    for outcome in ['visit','conversion']:
        if not set(data[outcome].unique()).issubset({0,1}):
            raise ValueError(f'Unexpected {outcome}')
    if (data['spend']<0).any() or not ((data['spend']>0)==(data['conversion']==1)).all():
        raise ValueError('spend vs conversion consistency check failed')
    data['arm']=pd.Categorical(data['segment'],categories=ARMS).codes.astype(int)
    data['log_history']=np.log1p(data['history'].clip(lower=0))
    data['buyer_type']=np.select(
      [(data.mens==1)&(data.womens==0),(data.mens==0)&(data.womens==1),(data.mens==1)&(data.womens==1)],
      ['mens_only','womens_only','both'],default='neither')
    return data,{'csv_path':str(path),'sha256':hashlib.sha256(raw).hexdigest(), 'size_bytes':len(raw)}


def prepare_model(train,test):
    numerical=['recency','log_history','mens','womens','newbie']
    categorical=['zip_code','channel']
    enc=OneHotEncoder(handle_unknown='ignore',sparse_output=False)
    pre=ColumnTransformer([('n',StandardScaler(),numerical),('c',enc,categorical)],remainder='drop')
    return pre.fit_transform(train), pre.transform(test)


def train_arm_models(Xtrain,Xtest,arms,y,kind='linear',binary=True):
    out=np.empty((Xtest.shape[0],3),float)
    for a in range(3):
        where=(arms==a)
        if binary:
            if len(np.unique(y[where]))<2:
                out[:,a]=np.mean(y[where]);continue
            if kind=='gbm':
                model=HistGradientBoostingClassifier(max_iter=75,max_leaf_nodes=9,
                     learning_rate=.05,min_samples_leaf=150,l2_regularization=20,random_state=SEED)
            else:
                model=LogisticRegression(C=.5,max_iter=500,solver='lbfgs',random_state=SEED)
            model.fit(Xtrain[where],y[where]);out[:,a]=model.predict_proba(Xtest)[:,1]
        else:
            # Constant-arm outcome regression: conservative, avoids overfitting sparse revenue.
            out[:,a]=np.mean(y[where])
    return out


def ate(data):
    results=[]
    for outcome in ['visit','conversion','spend']:
        control=data.loc[data.arm==0,outcome].to_numpy(float)
        for a,name in [(1,'Mens E-Mail'),(2,'Womens E-Mail'),(3,'Either E-Mail (pooled)')]:
            treat=data.loc[data.arm!=0 if a==3 else data.arm==a,outcome].to_numpy(float)
            d=treat.mean()-control.mean()
            se=np.sqrt(treat.var(ddof=1)/len(treat)+control.var(ddof=1)/len(control))
            results.append({'outcome':outcome,'treatment':name,'n_treated':len(treat),'n_control':len(control),
                 'treated_mean':treat.mean(),'control_mean':control.mean(),'ate':d,'se':se,
                 'ci_low':d-1.96*se,'ci_high':d+1.96*se,'pvalue':2*norm.sf(abs(d/se)) if se else np.nan})
    return pd.DataFrame(results)


def balance(data):
    out=[]
    count=data.groupby('arm').size().reindex(range(3)).to_numpy()
    chisq=((count-len(data)/3)**2/(len(data)/3)).sum()
    dummies=pd.get_dummies(data[['zip_code','channel']],dtype=float)
    features=pd.concat([data[['recency','log_history','mens','womens','newbie']],dummies],axis=1)
    for a in (1,2):
        for col in features.columns:
            x=features.loc[data.arm==a,col];c=features.loc[data.arm==0,col]
            s=np.sqrt((x.var(ddof=1)+c.var(ddof=1))/2)
            out.append({'comparison':f'{ARMS[a]} vs control','covariate':col,
                        'smd':(x.mean()-c.mean())/s if s>0 else 0.})
    return pd.DataFrame(out),{'group_sizes':{ARMS[a]:int(count[a]) for a in range(3)},
             'srm_chisq':float(chisq),'srm_pvalue':float(chi2.sf(chisq,2)),
             'max_abs_smd':float(np.max(np.abs(pd.DataFrame(out).smd)))}


def segment_ates(data):
    rows=[]
    for grp,g in data.groupby('buyer_type'):
        c=g.loc[g.arm==0]
        for a in (1,2):
            t=g.loc[g.arm==a]
            for outcome in ('visit','conversion'):
                if len(t)<30 or len(c)<30:continue
                vals=t[outcome].to_numpy(float);ctl=c[outcome].to_numpy(float)
                d=vals.mean()-ctl.mean()
                se=np.sqrt(vals.var(ddof=1)/len(vals)+ctl.var(ddof=1)/len(ctl))
                rows.append({'buyer_type':grp,'outcome':outcome,'treatment':ARMS[a],
                     'n_treatment':len(t),'n_control':len(c),'ate':d,'se':se,
                     'ci_low':d-1.96*se,'ci_high':d+1.96*se})
    return pd.DataFrame(rows)


def policy_top(scores,arms,q):
    n=len(scores);k=round(n*q);choice=np.zeros(n,dtype=int)
    idx=np.argsort(-np.asarray(scores),kind='stable')[:k]
    choice[idx]=np.asarray(arms)[idx] if np.ndim(arms) else arms
    return choice


def build_policies(train,test,preds,rate):
    # All ranking scores use pre-treatment covariates and TRAINING labels only.
    rng=np.random.default_rng(SEED)
    random_score=rng.random(len(test))
    random_arm=rng.choice([1,2],size=len(test))
    history=test.history.to_numpy()
    pvisit=preds['visit_linear'];cvisit=preds['conversion_linear']
    vlift=preds['visit_gbm'][:,1:]-preds['visit_gbm'][:,[0]]
    llift=pvisit[:,1:]-pvisit[:,[0]]
    clift=cvisit[:,1:]-cvisit[:,[0]]
    varms=np.argmax(vlift,axis=1)+1
    larms=np.argmax(llift,axis=1)+1
    carms=np.argmax(clift,axis=1)+1
    # Dominant (in train) creative for non-causal rank baselines.
    mean_visit=train.groupby('arm').visit.mean()
    best_arm=int((mean_visit.loc[[1,2]]-mean_visit.loc[0]).idxmax())
    # Transparent coarse segment rule estimates treatment effect in train only.
    gains={}
    for g,subset in train.groupby('buyer_type'):
        baseline=subset.loc[subset.arm==0,'visit'].mean()
        gains[g]=[subset.loc[subset.arm==a,'visit'].mean()-baseline for a in (1,2)]
    segment_gain=np.array([gains[g] for g in test.buyer_type])
    sgain=np.max(segment_gain,axis=1)
    sarm=np.argmax(segment_gain,axis=1)+1
    return {
      'random_mix':policy_top(random_score,random_arm,rate),
      'random_best_creative':policy_top(random_score,best_arm,rate),
      'history_spend':policy_top(history,best_arm,rate),
      'baseline_visit_probability':policy_top(pvisit[:,0],best_arm,rate),
      'baseline_purchase_probability':policy_top(cvisit[:,0],best_arm,rate),
      'simple_purchase_category_rule':policy_top(sgain+1e-9*history,sarm,rate),
      'causal_logit_visit':policy_top(np.max(llift,axis=1),larms,rate),
      'causal_gbm_visit':policy_top(np.max(vlift,axis=1),varms,rate),
      'causal_logit_conversion':policy_top(np.max(clift,axis=1),carms,rate),
    }


def aipw_contribution(y,observed_arm,choice,regressions):
    n=len(y)
    # A three-arm experiment: propensity P(A=a|X)=1/3 for a=0,1,2.
    return regressions[np.arange(n),choice] + 3*(observed_arm==choice)*(y-regressions[np.arange(n),choice])


def evaluate(data_train,data_test,Xtrain,Xtest,rate,regressions):
    arms_train=data_train.arm.to_numpy(); a=data_test.arm.to_numpy(); n=len(data_test)
    predictions={}
    for outcome in ('visit','conversion'):
        y=data_train[outcome].to_numpy()
        predictions[outcome+'_linear']=train_arm_models(Xtrain,Xtest,arms_train,y,'linear')
        if outcome=='visit':
            predictions[outcome+'_gbm']=train_arm_models(Xtrain,Xtest,arms_train,y,'gbm')
    policies=build_policies(data_train,data_test,predictions,rate)
    rows=[]; contrasts=[]
    for outcome in ('visit','conversion','spend'):
        y=data_test[outcome].to_numpy(float)
        m=regressions[outcome]
        base=aipw_contribution(y,a,np.zeros(n,dtype=int),m)
        contributions={}
        for name,policy in policies.items():
            phi=aipw_contribution(y,a,policy,m)-base
            contributions[name]=phi
            value=phi.mean();se=phi.std(ddof=1)/np.sqrt(n)
            rows.append({'budget_share':rate,'outcome':outcome,'policy':name,'value_vs_no_email':value,
                 'se':se,'ci_low':value-1.96*se,'ci_high':value+1.96*se,
                 'units':'outcome units per eligible user','test_n':n,
                 'actual_selected_share':float((policy>0).mean())})
        # Paired influence function contrast; do not compare significance from overlapping CIs.
        for benchmark in ['random_mix','baseline_purchase_probability','history_spend','simple_purchase_category_rule']:
            delta=contributions['causal_gbm_visit']-contributions[benchmark]
            se=delta.std(ddof=1)/np.sqrt(n)
            contrasts.append({'budget_share':rate,'outcome':outcome,'policy':'causal_gbm_visit',
                    'vs':benchmark,'difference':delta.mean(),'se':se,
                    'ci_low':delta.mean()-1.96*se,'ci_high':delta.mean()+1.96*se,
                    'pvalue':2*norm.sf(abs(delta.mean()/se)) if se>0 else np.nan})
    return pd.DataFrame(rows),pd.DataFrame(contrasts)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--csv',default='hillstrom.csv')
    p.add_argument('--download',action='store_true')
    p.add_argument('--out',default='pilot_results')
    a=p.parse_args()
    out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    data,source=get_data(a.csv,a.download)
    all_balance,checks=balance(data)
    all_ate=ate(data)
    all_segments=segment_ates(data)
    data_train,data_test=train_test_split(data,test_size=.5,stratify=data.arm,random_state=SEED)
    data_train=data_train.reset_index(drop=True);data_test=data_test.reset_index(drop=True)
    Xtrain,Xtest=prepare_model(data_train,data_test)
    nuisance={}
    for outcome in ('visit','conversion','spend'):
        nuisance[outcome]=train_arm_models(Xtrain,Xtest,data_train.arm.to_numpy(),
              data_train[outcome].to_numpy(),binary=(outcome!='spend'))
    evaluations=[];comparisons=[]
    for q in [.1,.2,.3,.5]:
        values,contrast=evaluate(data_train,data_test,Xtrain,Xtest,q,nuisance)
        evaluations.append(values);comparisons.append(contrast)
    vals=pd.concat(evaluations,ignore_index=True)
    diffs=pd.concat(comparisons,ignore_index=True)
    # The single primary pilot contrast is predeclared: q=20%, outcome=visit,
    # causal GBM visit vs simple_purchase_category_rule. Others exploratory.
    primary=diffs[(diffs.budget_share==.2)&(diffs.outcome=='visit')&
                  (diffs.vs=='simple_purchase_category_rule')].iloc[0].to_dict()
    for filename,frame in [('randomization_balance.csv',all_balance),('average_effects.csv',all_ate),
                           ('subgroup_effects.csv',all_segments),('policy_values.csv',vals),
                           ('paired_policy_contrasts.csv',diffs)]:
        frame.to_csv(out/filename,index=False,float_format='%.10g')
    info={'source':source,'randomization':checks,'n_train':len(data_train),'n_test':len(data_test),
           'observed_purchase_events':int(data.conversion.sum()),
           'predeclared_primary_comparison':primary,
           'limitations':['exploratory pilot, not a preregistered confirmatory study',
              'single historical RCT with three treatment arms',
              'no actual campaign costs or gross margins',
              'sparse conversion and heavy-tailed spend; imprecise policy comparisons',
              'models chosen without test-set tuning; all multiple comparisons exploratory except predeclared primary contrast']}
    (out/'summary.json').write_text(json.dumps(info,ensure_ascii=False,indent=2,default=float),encoding='utf-8')
    print(json.dumps(info,ensure_ascii=False,indent=2,default=float))

if __name__=='__main__':
    main()