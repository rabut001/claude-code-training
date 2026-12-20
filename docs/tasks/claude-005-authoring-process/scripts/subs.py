import json, glob, os, re, collections
base = os.path.expanduser('~/.claude/projects/-home-rabut-repos-claude-code-training')
since='2026-12-13'
def classify(p):
    rules=[('blind-full',r'正解を隠|sheet\.md|Solve each|You are taking|answer key|exam candidate'),('options-only',r'options only|選択肢だけ|only the options'),
           ('realism',r'realism|現場の確認|walkthrough|practitioner|field'),('notes(ts)',r'まとめ資料|notes/ts|skill file|ts/\d'),('plan',r'計画|plan/d\d|plan file'),
           ('translation',r'和訳|translat|日本語訳|ja-'),('review',r'レビュー|review'),('explore',r'調べ|探して|search|find')]
    for n,r in rules:
        if re.search(r,p,re.I): return n
    return 'other'
agg=collections.defaultdict(collections.Counter); ex={}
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
            c['out']+=u.get('output_tokens',0); c['cr']+=u.get('cache_read_input_tokens',0); c['cc']+=u.get('cache_creation_input_tokens',0); c['turns']+=1
    if day<since: continue
    k=classify(first or ''); c['n']+=1; agg[k].update(c); ex.setdefault(k,(first or '')[:150].replace('\n',' '))
for k,c in sorted(agg.items(), key=lambda t:-t[1]['cr']):
    print(f"{k:13} n={c['n']:3d} turns={c['turns']:5d} out={c['out']/1e6:5.2f}M cr={c['cr']/1e6:6.1f}M cc={c['cc']/1e6:5.2f}M | {ex[k]}")
