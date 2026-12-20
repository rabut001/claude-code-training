import json, glob, os, collections
base = os.path.expanduser('~/.claude/projects/-home-rabut-repos-claude-code-training')
rows=[]
for f in glob.glob(base+'/*/subagents/*.jsonl'):
    first=None; c=collections.Counter(); seen=set(); day=''
    for line in open(f,errors='ignore'):
        try: d=json.loads(line)
        except: continue
        if not day: day=(d.get('timestamp') or '')[:10]
        m=d.get('message') or {}
        if first is None and d.get('type')=='user':
            cc=m.get('content'); first=cc if isinstance(cc,str) else ' '.join(x.get('text','') for x in cc if isinstance(x,dict))
        if d.get('type')=='assistant' and m.get('id') not in seen:
            seen.add(m.get('id')); u=m.get('usage') or {}
            c['cr']+=u.get('cache_read_input_tokens',0)+u.get('cache_creation_input_tokens',0); c['out']+=u.get('output_tokens',0); c['t']+=1
    if day>='2026-12-13': rows.append((c['cr'],c['t'],c['out'],day,(first or '')[:110].replace('\n',' ')))
rows.sort(reverse=True)
import itertools
for r in rows[:40]: print(f"{r[0]/1e6:6.1f}M t={r[1]:4d} out={r[2]/1e3:5.0f}k {r[3]} {r[4]}")
print(len(rows), sum(r[0] for r in rows)/1e6)
