import json, glob, os, re, collections
base = os.path.expanduser('~/.claude/projects/-home-rabut-repos-claude-code-training')
since = '2026-12-13'
def cat(s):
    s=re.sub(r'/home/rabut/repos/claude-code-training[^/ ]*/','',s)
    for pat,name in [(r'notes/00-exam\.md','notes/00-exam.md'),(r'notes/ts/','notes/ts/*'),(r'plan/README','plan/README.md'),(r'review/README','review/README.md'),
                     (r'authoring-guide','authoring-guide.md'),(r'batches\.md','batches.md'),(r'roadmap','roadmap'),(r'/plan/d\d|plan/d\d','plan/*.json'),
                     (r'review/b\d+|review/pilot|review/realism','review/<batch>.md'),(r'verdicts','verdicts.json'),(r'sources/chunks|chunks/','sources chunks'),(r'index/','sources index'),
                     (r'sources\.md','sources.md'),(r'data/questions|src/data','questions'),(r'author-status','author-status'),(r'check_ccar_f','check_ccar_f out'),
                     (r'codex/.*\.log|\.last\.md','codex logs'),(r'docs/tasks/codex','codex task md'),(r'translation','translation'),(r'user-check','user-check'),(r'notes-input','notes-input'),
                     (r'glossary','glossary'),(r'\./dev check|dev check','dev check'),(r'tools/.*\.py','tools src'),(r'git (diff|log|show)','git diff/log')]:
        if re.search(pat,s): return name
    return "other:"+(s.split()[0] if s.split() else "")[:25]
tot=collections.Counter(); cnt=collections.Counter()
files = [f for f in glob.glob(base+'/*.jsonl')]
for f in files:
    sid=os.path.basename(f)[:-6]
    paths=[f]+glob.glob(f'{base}/{sid}/subagents/*.jsonl')
    for p in paths:
        who='sub' if 'subagents' in p else 'main'
        uses={}
        for line in open(p,errors='ignore'):
            try: d=json.loads(line)
            except: continue
            if (d.get('timestamp') or '')<since: continue
            m=d.get('message') or {}
            c=m.get('content')
            if not isinstance(c,list): continue
            for x in c:
                if not isinstance(x,dict): continue
                if x.get('type')=='tool_use':
                    i=x.get('input',{})
                    uses[x['id']]=str(i.get('file_path') or i.get('command') or i.get('pattern') or i.get('prompt','')[:80])
                elif x.get('type')=='tool_result':
                    cc=x.get('content'); n=len(json.dumps(cc,ensure_ascii=False)) if not isinstance(cc,str) else len(cc)
                    k=(who,cat(uses.get(x.get('tool_use_id'),'')))
                    tot[k]+=n; cnt[k]+=1
for (who,k),n in sorted(tot.items(), key=lambda t:-t[1])[:45]:
    print(f"{who:4} {k:20} {n/1e6:7.2f}M chars  {cnt[(who,k)]:5d} calls")
