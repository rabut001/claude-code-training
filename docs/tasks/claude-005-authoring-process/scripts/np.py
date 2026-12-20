import json, glob, os, collections, re
base = os.path.expanduser('~/.claude/projects/-home-rabut-repos-claude-code-training')
def eff(u): return u.get('cache_read_input_tokens',0)*0.1+u.get('cache_creation_input_tokens',0)*1.25+u.get('input_tokens',0)+u.get('output_tokens',0)*5
cat=collections.Counter(); tot=0
for f in glob.glob(base+'/*/subagents/*.jsonl'):
    first=None; e=0; seen=set(); day=''
    for line in open(f,errors='ignore'):
        d=json.loads(line); day=day or (d.get('timestamp') or '')[:10]
        m=d.get('message') or {}
        if first is None and d.get('type')=='user':
            c=m.get('content'); first=c if isinstance(c,str) else ' '.join(x.get('text','') for x in c if isinstance(x,dict))
        if d.get('type')=='assistant' and m.get('id') not in seen: seen.add(m.get('id')); e+=eff(m.get('usage') or {})
    if day<'2026-12-13': continue
    p=first or ''
    k='notes/plan' if re.search(r'study.notes|summary notes|notes-input|_brief|task instructions from this file',p) else ('solver/realism' if re.search(r'practice question|Options without|practice exam|Answer the',p) else 'other')
    cat[k]+=e; tot+=e
print({k:round(v/1e6,1) for k,v in cat.items()}, round(tot/1e6,1))
