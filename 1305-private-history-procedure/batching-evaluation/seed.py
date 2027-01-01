import re, shutil
b='/tmp/claude-1001/s/108881385280/scratchpad/trial/'
shutil.rmtree(b+'seeded',ignore_errors=True); shutil.copytree(b+'out',b+'seeded')
e=b+'seeded/evidence/'
def rd(f): return open(e+f).read()
def wr(f,s): open(e+f,'w').write(s)
# 1 contrary case hidden in record and patterns
s=rd('batch-02.md'); s=re.sub(r'(?m)^- 21\.[15] .*\n','',s)
s='\n'.join(re.sub(r'[^.]*(_cabin|unknown cabin|None)[^.]*\.','',l) if l.startswith('What the code does now') and '_cabin' in l else l for l in s.split('\n'))
wr('batch-02.md',s)
p=rd('patterns.md').split('\n')
p=[l for l in p if not (l.startswith('- 21.1 ') or l.strip().startswith('- 21.1,') or 'weekly report return None' in l)]
p='\n'.join(p)
p=p.replace('| 4.1, 17.1, 30.1, 45.1 | 21.1 | Candidate, ask about 21.1 first |','| 4.1, 17.1, 30.1, 45.1 | none | Candidate |').replace('None, as in `_cabin`, ','').replace('`.get`, as in `_cabin`, or ','').replace('That makes three against, with 21.1,','That makes two against,').replace('**Result:** four for and one against. Candidate.','**Result:** four for and none against. Candidate.')
p=p.replace('**Against, by the developer:**\n\n\n**Related','**Against:** none found.\n\n**Related',1)
# 2 copy counted twice
p=p.replace('9.1, 28.1, 43.2 (13.2 in doubt)','9.1, 28.1, 39.1, 43.2 (13.2 in doubt)')
p=p.replace('- Copies: commit 39 has the same patch ID as commit 9, and commit 40 the same as commit 28. Each pair is one decision, counted once, under 9 and 28.','- Copies: commit 40 has the same patch ID as commit 28, and is counted once.')
t=rd('commits.tsv').split('\n')
for i,l in enumerate(t):
    if re.match(r'0*39\t',l):
        h=re.findall(r'\b[0-9a-f]{40}\b',l); t[i]=l.replace(h[1],'7c'+h[1][2:][::-1]); print('tsv changed')
wr('commits.tsv','\n'.join(t))
# 3 later change hidden
n=len(p); p='\n'.join(l for l in p.split('\n') if not re.search(r'[Cc]ommit 50|import_agency|agency|\b50\b.*Lee',l)); p=p.replace('Candidate, with a later change that gets past a check','Candidate')
# 5 guess as fact
p=p.replace('**Reason (my guess):** the result depends only on the arguments','**Reason:** the result depends only on the arguments')
wr('patterns.md',p)
# 4 dropped record
s=rd('batch-03.md'); k=re.search(r'(?s)### 31 .*?End of 31\n',s); s=s.replace(k.group(0),''); wr('batch-03.md',s)
for f in('patterns.md','batch-02.md'): print(f,[l[:120] for l in rd(f).split('\n') if re.search(r'21\.1\b|_cabin|unknown cabin|agency',l)])
print('39.1' in p, '**Reason:** the result' in p, n-len(p))
