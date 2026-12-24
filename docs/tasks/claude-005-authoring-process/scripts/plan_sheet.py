"""計画の確認の用紙（docs/authoring/templates/review/plan-check.md）を3枚作る。段階5-2でコマンドができるまでの代わり。

使い方（リポジトリの直下で）: python3 docs/tasks/claude-005-authoring-process/scripts/plan_sheet.py <出力フォルダ> <種> <計画.json>...
番号と正解の対応は <出力フォルダ>-key.json に書く（確認役には見せない）。ドロップダウンには対応していない。
"""
import json,random,sys,re,pathlib
out=pathlib.Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
t=open(pathlib.Path(__file__).resolve().parents[4]/'docs/authoring/templates/review/plan-check.md').read()
b=[x.strip('\n') for x in re.split(r'^---8<---$',t,flags=re.M)][1::2]
heads=[x.split('### Q1')[0] for x in b[:3]]; reply=b[3]
P=[json.load(open(p)) for p in sys.argv[3:]]
r=random.Random(sys.argv[2]); r.shuffle(P)
o,s,a,key=[heads[0]],[heads[1]],[heads[2]],{}
for n,p in enumerate(P,1):
    ops=[(c['point'],True) for c in p['correct']]+[(w['point'],False) for w in p['wrong']]
    r.shuffle(ops); L='ABCDEF'; key[f'Q{n}']=[p['id'],''.join(L[i] for i,x in enumerate(ops) if x[1])]
    o.append(f"### Q{n}\n\n{p['question']}\n\n"+'\n'.join(f"{L[i]}. {x}" for i,(x,_) in enumerate(ops))+'\n')
    s.append(f"### Q{n}\n\n{p['situation']}\n\n{p['question']}\n\n"+'\n'.join(f"{L[i]}. {x}"+(' (intended answer)' if c else '') for i,(x,c) in enumerate(ops))+'\n')
    a.append(f"### Q{n}\n\n"+'\n'.join('- '+x for x in p['avoid'])+'\n')
(out/'1-options.md').write_text('\n'.join(o)); (out/'2-story.md').write_text('\n'.join(s)); (out/'3-avoid.md').write_text('\n'.join(a))
(out.parent/(out.name+'-key.json')).write_text(json.dumps(key,indent=1)); (out.parent/(out.name+'-reply.txt')).write_text(reply)
