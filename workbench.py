#!/usr/bin/env python3
"""Offline research catalog. No connections, file scans, deletion, render, inference or installation."""
import argparse
import json
from pathlib import Path
import re
import sys
ROOT=Path(__file__).resolve().parent
IDS={'raea':'creative','ragflow':'knowledge','motty':'remote','mangodisk':'storage','pagekin':'writing'}
GATES={
 'raea': ['Confirm FSL competing-use restriction and separate media rights.', 'Use a new synthetic scene, reviewed local renderer and fixed GPU/time budget.', 'Verify clip dimensions, frames, local output and actual visual quality; no old project migration.'],
 'ragflow':['Use disposable network, database and synthetic docs; no actual credentials or cloud.', 'Verify actual model/embedding/reranker endpoints and resource budget, provenance and egress.', 'Measure retrieval precision/recall and reference correctness; verify isolated deletion and process stop.'],
 'motty':['Review signing, SSH host verification, credential handling, agent permissions, sync and MCP settings; no real keys.', 'If later authorized, use isolated disposable SSH endpoint with synthetic data only; no remote desktop or tunnel to real hosts.', 'Check deny/observe behavior and host identity; no public listener; prove no unauthorized commands or data flow.'],
 'mangodisk':['No real drive scan or cleanup. Use disposable synthetic directory/volume in a separate test environment.', 'Compare reported bytes and duplicates against known fixtures; inspect proposed deletions without applying.', 'Test only authorized disposable deletion after backup; verify restore and out-of-scope preservation; no system changes.'],
 'pagekin':['Review exact package signing and provider terms; never bypass OS security.', 'Use non-sensitive synthetic text, approved local endpoints and disabled external backup; verify actual egress and model calls.', 'Check long-form consistency, save/reopen/export and revision history; no real project import or external account.']}
class ReviewError(ValueError):pass

def require(ok,msg):
    if not ok:raise ReviewError(msg)

def safe(s):return isinstance(s,str) and re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*',s) and all(x not in ('.','..') for x in s.split('/'))

def validate(d):
    require(isinstance(d,dict) and d.get('schema')==1,'invalid schema')
    rows=d.get('items');require(isinstance(rows,list) and len(rows)==5,'expected five records')
    seen=set();repos=set()
    for r in rows:
        require(isinstance(r,dict) and isinstance(r.get('id'),str) and r['id'] in IDS and r['id'] not in seen and r.get('category')==IDS[r['id']],'invalid/duplicate ID');seen.add(r['id'])
        repo=r.get('repo');require(safe(repo) and repo.count('/')==1 and repo.lower() not in repos,'invalid/duplicate repo');repos.add(repo.lower())
        require(r.get('url')=='https://github.com/'+repo,'invalid URL')
        require(isinstance(r.get('commit'),str) and re.fullmatch('[a-f0-9]{40}',r['commit']),'invalid SHA')
        require(safe(r.get('readme')) and r.get('verification')=='metadata-source-only','invalid README or evidence claim')
        rel=r.get('release');require(isinstance(rel,dict) and safe(rel.get('tag')) and rel.get('url')==r['url']+'/releases/tag/'+rel['tag'] and rel.get('prerelease') is False,'invalid release')
        require(isinstance(rel.get('commit'),str) and re.fullmatch('[a-f0-9]{40}',rel['commit']),'invalid release SHA')
        for k in ('summary_en','summary_ja','runtime_en','runtime_ja','license_en','license_ja','risk_en','risk_ja'):
            require(isinstance(r.get(k),str) and r[k].strip(),'missing '+k)
    return d

def load():return validate(json.loads((ROOT/'sources.lock.json').read_text(encoding='utf-8')))

def plan(data,id):
    require(id in IDS,'invalid tool')
    r=next(x for x in data['items'] if x['id']==id)
    return {'id':id,'scope':'planning-only-no-execution','source':r['url']+'/blob/'+r['commit']+'/'+r['readme'],'release_candidate':r['release'],'review_ja':r['risk_ja'],'gates':[{'requirement':g,'status':'pending'} for g in GATES[id]],'gate':'Independent authorization required before any actual trial. No external connection or deletion is authorized by this plan.'}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest='cmd',required=True);s.add_parser('validate');s.add_parser('sources');q=s.add_parser('list');q.add_argument('--category',choices=sorted(IDS.values()));q=s.add_parser('plan');q.add_argument('id',choices=IDS)
    a=p.parse_args(argv)
    try:
        d=load()
        if a.cmd=='validate':print('PASS: five pinned records; metadata only.');return 0
        elif a.cmd=='plan':out=plan(d,a.id)
        elif a.cmd=='list':out=[{'id':x['id'],'repo':x['repo'],'summary':x['summary_ja']} for x in d['items'] if a.category is None or x['category']==a.category]
        else:out=d
        print(json.dumps(out,ensure_ascii=False,indent=2));return 0
    except (OSError,ValueError,TypeError,KeyError) as e:print(f'Review error: {e}',file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
