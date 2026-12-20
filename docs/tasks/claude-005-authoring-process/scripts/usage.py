import json, glob, os, sys, collections
base = os.path.expanduser('~/.claude/projects/-home-rabut-repos-claude-code-training')
def scan(path):
    out=collections.Counter(); first=None; ts=[]; seen=set()
    for line in open(path, errors='ignore'):
        try: d=json.loads(line)
        except: continue
        t=d.get('timestamp')
        if t: ts.append(t)
        if d.get('type')=='user' and first is None:
            c=d.get('message',{}).get('content')
            if isinstance(c,str): first=c
            elif isinstance(c,list):
                for x in c:
                    if isinstance(x,dict) and x.get('type')=='text' and not x['text'].startswith('<'): first=x['text']; break
        if d.get('type')=='assistant':
            m=d.get('message',{}); mid=m.get('id')
            if mid in seen: continue
            seen.add(mid)
            u=m.get('usage') or {}
            out['out']+=u.get('output_tokens',0); out['in']+=u.get('input_tokens',0)
            out['cr']+=u.get('cache_read_input_tokens',0); out['cc']+=u.get('cache_creation_input_tokens',0); out['turns']+=1
    return out, (first or '').replace('\n',' ')[:90], (min(ts)[:10] if ts else '')
rows=[]
for f in sorted(glob.glob(base+'/*.jsonl')):
    sid=os.path.basename(f)[:-6]
    m,first,day=scan(f)
    sub=collections.Counter(); n=0
    for sf in glob.glob(f'{base}/{sid}/subagents/*.jsonl'):
        s,_,_=scan(sf); sub.update(s); n+=1
    rows.append((day,sid[:8],m,sub,n,first))
rows.sort()
def k(x): return f"{x/1e6:6.1f}M"
print("day        sid      main_out main_cr  main_cc | sub_n sub_out sub_cr  sub_cc | first")
T=collections.Counter(); S=collections.Counter()
for day,sid,m,s,n,first in rows:
    T.update(m); S.update(s)
    print(day,sid,k(m['out']),k(m['cr']),k(m['cc']),'|',f"{n:4d}",k(s['out']),k(s['cr']),k(s['cc']),'|',first)
print('TOTAL main',{a:k(b) for a,b in T.items()}); print('TOTAL sub',{a:k(b) for a,b in S.items()})
