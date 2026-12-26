"""過去の試験の問題と公式サンプルの見分けの用紙を作る。使い方: past.py <出力先> <.cache の場所>"""
import json,subprocess,random,glob,re,sys
S,C=sys.argv[1:3]; r=random.Random(26)
def show(q):
    o=list(q['en']['options']); r.shuffle(o)
    return q['en']['question']+'\n\n'+'\n'.join(f"{'ABCDE'[k]}. {x['text']}" for k,x in enumerate(o))
items=[]
for e in ['ccar-f','ccdv-f-2612','ccar-p-2612']:
    fs=sorted(glob.glob(f'data/questions/{e}/*/*.json')); by={}
    for f in fs:
        q=json.load(open(f))
        if q['type']=='single': by.setdefault(q['domain'],[]).append(q)
    ds=sorted(by); r.shuffle(ds)
    for k in range(8): items.append((e,(q:=by[ds[k%len(ds)]].pop(r.randrange(len(by[ds[k%len(ds)]]))))['id'],q))
for rev,g,ids in [('a94028b8','v1',['2.1-001','2.2-001','2.2-002']),('d90c14e3','v2',['2.1-001','2.2-002','2.4-001'])]:
    for i in ids: items.append((g,i,json.loads(subprocess.check_output(['git','show',f'{rev}:data/questions/ccdv-p/d2/ccdvp-og-{i}.json']))))
r.shuffle(items)
open(S+'/questions.md','w').write('# Questions\n\n'+'\n\n'.join(f'### Q{n}\n\n{show(q)}' for n,(_,_,q) in enumerate(items,1)))
json.dump({f'Q{n}':[g,i] for n,(g,i,_) in enumerate(items,1)},open(S+'/../past-key.json','w'))
def samp(p):
    t=open(f'{C}/{p}/sources/chunks/S01.md').read()
    if p=='ccar-f':
        t=t[t.index('Question 1: Production'):t.index('10. How the Exam')]
        t=re.sub(r'Correct\s+Answer:.*?(?=\nQuestion \d+:|\nScenario:|\Z)','\n',t,flags=re.S)
        t=re.sub(r'Scenario:.*','',t)
    else:
        a=[m.start() for m in re.finditer(r'^\s*Sample 1\b',t,re.M)][0]; t=t[a:t.index('Answer key and rationale')]
        t=re.sub(r'(Sample \d) ·.*(\n.*Grounding)?',r'\1',t)
    return re.sub(r'\n{3,}','\n\n',re.sub(r'Claude Certification Program.*','',t))
open(S+'/sets.md','w').write('# Reference sets\n\n'+'\n\n'.join(f'## Set {n}\n\n{samp(p)}' for n,p in enumerate(['ccar-f','ccdv-f-2612','ccar-p-2612','ccdv-p'],1)))
print(len(items))
