import json, glob, os, collections
base = os.path.expanduser('~/.claude/projects/-home-rabut-repos-claude-code-training')
def scan(path):
    c=collections.Counter(); seen=set(); day=''
    for line in open(path,errors='ignore'):
        try: d=json.loads(line)
        except: continue
        if not day and d.get('timestamp'): day=d['timestamp'][:10]
        m=d.get('message') or {}
        if d.get('type')=='assistant' and m.get('id') not in seen:
            seen.add(m.get('id')); u=m.get('usage') or {}
            c['out']+=u.get('output_tokens',0); c['cr']+=u.get('cache_read_input_tokens',0); c['cc']+=u.get('cache_creation_input_tokens',0); c['in']+=u.get('input_tokens',0); c['t']+=1
    return c,day
def eff(c): return c['cr']*0.1+c['cc']*1.25+c['in']+c['out']*5
M=collections.Counter(); S=collections.Counter()
for f in glob.glob(base+'/*.jsonl'):
    sid=os.path.basename(f)[:-6]; c,day=scan(f)
    if day<'2026-12-13': continue
    s=collections.Counter()
    for sf in glob.glob(f'{base}/{sid}/subagents/*.jsonl'): s.update(scan(sf)[0])
    M.update(c); S.update(s)
    print(f"{day} {sid[:8]} turns={c['t']:5d} avgctx={(c['cr']+c['cc'])/max(c['t'],1)/1e3:5.0f}k eff_main={eff(c)/1e6:5.1f}M eff_sub={eff(s)/1e6:5.1f}M")
print('main eff',eff(M)/1e6,'sub eff',eff(S)/1e6, 'main out',M['out']/1e6,'sub out',S['out']/1e6)
print('cost share: main cr',M['cr']*0.1/eff(M),' out',M['out']*5/eff(M),' cc',M['cc']*1.25/eff(M))
