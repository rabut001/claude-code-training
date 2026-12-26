import json,subprocess,random,glob,re,sys
S=sys.argv[1]
def git(rev,p): return json.loads(subprocess.check_output(['git','show',f'{rev}:{p}']))
def cur(ex,i): return json.load(open(glob.glob(f'data/questions/{ex}/*/{i}.json')[0]))
def show(q,mark=False,order=None):
    o=list(q['en']['options']); 
    if order: order.shuffle(o)
    ans=q['answer'] if isinstance(q['answer'],list) else [q['answer']]
    return q['en']['question']+'\n\n'+'\n'.join(f"{'ABCDE'[k]}. {x['text']}"+(' (correct)' if mark and x['id'] in ans else '') for k,x in enumerate(o))
def pick(ex,ids): return [cur(ex,i) for i in ids]
ex={'f':pick('ccar-f',['ccarf-og-1.2-004','ccarf-og-3.2-006']),'d':pick('ccdv-f-2612',['ccdvf2612-og-2.1-004','ccdvf2612-og-5.2-005']),
    'p':pick('ccar-p-2612',['ccarp2612-og-3.8-001','ccarp2612-og-1.6-002'])}
v2={i:git('d90c14e3',f'data/questions/ccdv-p/d2/ccdvp-og-{i}.json') for i in ['2.1-001','2.1-002','2.1-003','2.2-001','2.2-002','2.4-001','2.4-002']}
v1={i:git('a94028b8',f'data/questions/ccdv-p/d2/ccdvp-og-{i}.json') for i in v2}
ex['v']=[v2['2.1-002'],v2['2.4-001']]
cases={
'f':"""## Case: CCAR-F v1.1 (Architect, Foundations; 12 official samples)

- What decided the official samples: a wide mix. Enforce in code or instruct in a prompt (1, 3), where something is configured (4, 6), an exact flag (10), which part caused the failure (7), which workload suits which API (11), how to split work (12). Set in six fixed scenarios; the business itself never decides the answer.
- What we decided: 60 direct / 45 symptom / 45 tradeoff / 30 knowledge out of 180. Stem 30-100 words. Exact names and places may be tested, only names the guide itself lists.
- What happened: our first pilot was 6 questions, all "read the fault straight from the stem". The user said "too easy overall". Typing the 12 samples showed 4/3/3/2, and we set the mix from that. After that the pilot passed.
- Applies to: exams whose samples mix several forms, including exact names.
""",
'd':"""## Case: CCDV-F, Dec 2026 edition (Developer, Foundations; 3 official samples)

- What decided the official samples: how a technical mechanism behaves (which streaming event ends a message, how a cache prefix matches, what a tool description is for). Who the company is never matters. Sizes are given in words. Two of three show official identifiers.
- What we decided: 55 direct / 70 symptom / 40 tradeoff / 15 knowledge. Stem 30-100 words. Names or values alone never decide the answer.
- What happened: the first pilot had knowledge questions decided by exact names. The user said "too detailed and difficult", so names were banned as the deciding factor. In December 2026 the user found this ban had gone too far for this exam: sample 1 cannot be solved without knowing event names that the guide text does not list.
- Applies to: this exam's edition only, until its samples are read again.
""",
'p':"""## Case: CCAR-P, Dec 2026 edition (Architect, Professional; 3 official samples)

- What decided the official samples: which of several conflicting requirements is binding (1), a retry that repeats a completed action (2), which step cannot be undone (3). Facts the organization set (data residency) matter; no sample is decided by a number.
- What we decided: 40 direct / 60 symptom / 70 tradeoff / 10 knowledge. Stem 50-110 words. Names never decide. Mechanisms needed for the answer were explained in the stem. Half or more of the questions were built so that the usual advice fails on numbers, deadlines, or capacity.
- What happened: the pilot of 8 passed after small fixes. Later we counted: in 88 of 180 questions the reasons rest on numbers, although no official sample does. We now think that share is too high.
- Applies to: this exam's edition only. When the "usual advice fails on numbers" rule was carried to a developer exam, the user rejected the whole pilot.
""",
'v':"""## Case: CCDV-P v1.0 (Developer, Professional; 3 official samples)

- What decided the official samples: telling failure classes apart and handling each (1), calibrating a biased judge before trusting it (2), a control enforced outside the model (3). The mechanism is never explained in the stem. Amounts are given in words.
- What we decided first: rules carried over from the Architect exam (industry stories, numbers and deadlines, mechanisms explained in the stem, 140 words). The user rejected all 7 pilot questions: "These are CCAR questions, not CCDV questions. CCDV questions test whether you understand the terms in the guide."
- What we decided next: start from a term in the guide and the technique people confuse it with; the answer turns on how Claude and the code around it behave; no arithmetic; 60-90 words. 55 direct / 75 symptom / 40 tradeoff / 10 knowledge. All 7 rebuilt questions passed.
- Applies to: this exam's edition only.
"""}
head="""# Past cases

Each case shows how an earlier exam was read, what we decided, and what the reader of the finished questions said. A case is evidence of what goes wrong, not a default. Its decisions apply only to its own exam.

"""
def write(name,ks):
    t=head
    for k in ks:
        t+=cases[k]+'\nTwo questions the user accepted:\n\n'+'\n\n---\n\n'.join(show(q,True) for q in ex[k])+'\n\n'
    open(f'{S}/read/{name}','w').write(t)
write('cases-x.md','fdp'); write('cases-y.md','fdv')
# judge sheet
r=random.Random(7)
items=[('v1',i,q) for i,q in v1.items()]+[('v2',i,q) for i,q in v2.items()]
for e,ids in {'ccar-p-2612':['ccarp2612-og-3.8-002','ccarp2612-og-1.5-002','ccarp2612-og-5.4-001'],'ccdv-f-2612':['ccdvf2612-og-2.4-001','ccdvf2612-og-5.1-003','ccdvf2612-og-8.2-006']}.items():
    items+=[(e,i,cur(e,i)) for i in ids]
items=[x for x in items if x[2]['type']!='dropdown']; r.shuffle(items)
key={}; t=''
for n,(g,i,q) in enumerate(items,1):
    key[f'Q{n}']=[g,i]; t+=f'### Q{n}\n\n{show(q,False,r)}\n\n'
open(f'{S}/judge/questions.md','w').write('# Questions to sort\n\n'+t); json.dump(key,open(f'{S}/key.json','w'),indent=1)
print(len(items),{g:sum(1 for x in items if x[0]==g) for g in {x[0] for x in items}})
