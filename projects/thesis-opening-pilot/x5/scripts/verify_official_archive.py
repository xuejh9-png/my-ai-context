"""Verify small official ZIP members by public HTTP ranges, without downloading 625 MB.
Only archive metadata and verification summaries go into --out-dir.
Downloaded member contents remain in --cache-dir outside Git. ZIP64 is supported.
"""
import argparse
import gzip
import hashlib
import json
import struct
import urllib.request
import zlib
from pathlib import Path
import pandas as pd

URL='https://storage.yandexcloud.net/datasouls-ods/materials/9c6913e5/retailhero-uplift.zip'

def run(raw,cache,out):
    cache.mkdir(parents=True,exist_ok=True);out.mkdir(parents=True,exist_ok=True)
    def get(lo,hi):
        req=urllib.request.Request(URL,headers={'Range':f'bytes={lo}-{hi}'})
        with urllib.request.urlopen(req,timeout=30) as r:
            data=r.read()
            assert r.status==206 and len(data)==hi-lo+1,'range_response'
            return data
    with urllib.request.urlopen(urllib.request.Request(URL,method='HEAD'),timeout=30) as r:
        size=int(r.headers['Content-Length']);etag=r.headers.get('ETag')
    tail=get(max(0,size-65558),size-1);pos=tail.rfind(b'PK\x05\x06');assert pos>=0,'EOCD'
    end=struct.unpack_from('<4s4H2IH',tail,pos);cdsize,cdstart=end[5:7]
    cd=get(cdstart,cdstart+cdsize-1);i=0;members=[];payloads={}
    while cd[i:i+4]==b'PK\x01\x02':
        h=struct.unpack_from('<4s6H3I5H2I',cd,i)
        name=cd[i+46:i+46+h[10]].decode();extra=cd[i+46+h[10]:i+46+h[10]+h[11]]
        u,c,offset=h[9],h[8],h[-1];j=0
        while j+4<=len(extra):
            tag,n=struct.unpack_from('<HH',extra,j);v=extra[j+4:j+4+n]
            if tag==1:
                k=0
                if u==0xffffffff:u=struct.unpack_from('<Q',v,k)[0];k+=8
                if c==0xffffffff:c=struct.unpack_from('<Q',v,k)[0];k+=8
                if offset==0xffffffff:offset=struct.unpack_from('<Q',v,k)[0]
            j+=4+n
        m={'name':name,'method':h[4],'crc32':h[7],'compressed':c,'uncompressed':u,'offset':offset}
        members.append(m);i+=46+h[10]+h[11]+h[12]
        if name not in ['data/clients.csv','data/uplift_train.csv','data/uplift_test.csv','README','uplift_solution.py','requirements.txt']:continue
        dest=cache/name.replace('/','__')
        if dest.exists():data=dest.read_bytes()
        else:
            header=get(offset,offset+29);lh=struct.unpack('<4s5H3I2H',header)
            start=offset+30+lh[-2]+lh[-1];compressed=get(start,start+c-1)
            data=zlib.decompress(compressed,-15) if h[4]==8 else compressed
            dest.write_bytes(data)
        assert len(data)==u and zlib.crc32(data)==h[7],'member_integrity'
        payloads[name]=data;m['sha256_uncompressed']=hashlib.sha256(data).hexdigest()
    assert len(members)==end[4],'central_directory_member_count'
    comparisons={}
    for base in ['clients','uplift_train']:
        official=payloads['data/'+base+'.csv'];mirror=gzip.decompress((raw/(base+'.csv.gz')).read_bytes())
        assert mirror==official,'official_mirror_bytes_'+base
        comparisons[base]={'all_uncompressed_bytes_equal':True,'uncompressed_sha256':hashlib.sha256(official).hexdigest()}
    a,b,c=[set(pd.read_csv(cache/('data__'+base+'.csv'),usecols=['client_id'],dtype='str').client_id) for base in ['uplift_train','uplift_test','clients']]
    assert not a&b and a|b==c,'official_train_test_partition'
    result={'official_url':URL,'archive_bytes':size,'etag':etag,'members':members,
            'comparisons':comparisons,'official_partition':{'train':len(a),'test':len(b),'clients':len(c),'disjoint_and_complete':True},
            'notes':['Official ZIP not downloaded in full. Selected small members fetched by documented byte ranges.',
                     'No purchases byte-equality claim: large member not extracted.',
                     'README and baseline reviewed statically; baseline was NOT executed.',
                     'No LICENSE member present in this archive listing; this does not prove no license exists elsewhere.']}
    purchases=raw/'purchases.csv.gz'
    if purchases.exists():
        with purchases.open('rb') as f:
            f.seek(-8,2);crc,isize=struct.unpack('<II',f.read())
        member=next(m for m in members if m['name']=='data/purchases.csv')
        assert crc==member['crc32'] and isize==member['uncompressed']%(2**32),'purchases_crc_size'
        result['purchases_footer_comparison']={
            'crc32_matches':True,'uncompressed_size_mod_2pow32_matches':True,
            'warning':'CRC/size check only, not SHA256 equality to official purchases CSV. Official ZIP large member not extracted.'}
    (out/'official_archive_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print('PASS official ZIP CRC/size; clients and labels byte-identical to S3; train/test partition covers all clients')
    print('official train/test/clients:',len(a),len(b),len(c))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--raw-dir',type=Path,required=True);p.add_argument('--cache-dir',type=Path,required=True);p.add_argument('--out-dir',type=Path,required=True)
    a=p.parse_args();run(a.raw_dir,a.cache_dir,a.out_dir)
