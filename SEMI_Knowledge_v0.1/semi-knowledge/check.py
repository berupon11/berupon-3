"""Structural review only. No external packages or network."""
from pathlib import Path
import csv, sys
def read(name):
    with (Path(__file__).parent/'data'/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    d={}
    for r in rows:
        if None in r or not all(v and v.strip() for v in r.values()) or r['id'] in d:
            raise ValueError((name,r))
        d[r['id']]=r
    if not d: raise ValueError(name)
    return d
sources,legacy,cards,tests=map(read,['sources','legacy','cards','tests'])
def links(table,field,allowed,cover=False):
    seen=set()
    for k,r in table.items():
        for v in r[field].split():
            if v not in allowed: raise ValueError((k,field,v))
            seen.add(v)
    if cover and set(allowed)-seen: raise ValueError((field,set(allowed)-seen))
links(cards,'sources',sources)
links(cards,'legacy',legacy,True)
links(cards,'profile',set('PABC'))
links(tests,'card',cards,True)
if set(legacy)!={str(n).zfill(2) for n in range(1,33)}: raise ValueError('legacy IDs')
for k,r in cards.items():
    if r['status']!='open': raise ValueError('v0.1 supports open proposals only: '+k)
for k,r in sources.items():
    if not r['url'].startswith('https://'): raise ValueError(k)
print('Structure OK. Sources / legacy topics / cards / cases:',len(sources),len(legacy),len(cards),len(tests))
if len(sys.argv)>1:
    q=sys.argv[1]
    for k,r in cards.items():
        if q in [k,*r['sources'].split(),*r['legacy'].split()]:
            print(k,r['question'],r['sources'],[t for t,x in tests.items() if k in x['card'].split()])
