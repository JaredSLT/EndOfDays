#!/usr/bin/env python3
"""Fidelity checks old corpus -> wiki (2026-10-09 restructure).
Usage: python3 check_coverage.py OLD_ROOT [NEW_ROOT]
OLD_ROOT = extracted /workspace/endofdays-backup-2026-10-09.tar.gz (the pre-restructure tree).
1) appendix IDs: every ID with a bibliography row that is cited in the old corpus is cited in the new tree
   (a) anywhere, (b) outside bibliography / precedent annex / per-phase source lists, if it was cited outside the appendix before;
2) register rows: every L / P0 row of old outline section 2 exists in 04-decisions/register.md with the same text (struck spans removed);
3) line fidelity (cosmetic fixes logged 2026-10-09 and code-span links to new paths are ignored): every non-blank line of the old outline, research files, browser-pass results, README and old outlines exists in
   the new tree after normalisation (struck spans removed, link targets ignored, heading level ignored, ID anchors removed), or is
   kept whole in 06-project-log/struck-text-history.md; outline labels replaced by file/section titles are reported separately.
"""
import os,re,sys,glob,collections
OLD=os.path.abspath(sys.argv[1]); NEW=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else os.path.join(os.path.dirname(__file__),'..','..'))
SHOW=int(os.environ.get('SHOW','6'))
def rd(p): return open(p,encoding='utf-8').read()
def cos(l):
    # 2026-10-09 cleanup: ignore code-span links added for old paths and the logged cosmetic fixes
    # (see 06-project-log/cleanup-fixes-2026-10-09.md)
    l=re.sub(r'\[(`[^`]+`)\]\([^)]*\)',r'\1',l)
    l=re.sub(r'\s+',' ',l); l=re.sub(r'\(\s+','(',l); l=re.sub(r'(?<=[\w)*\]%°])\s+\.(?=\s|$|\*|\|)','.',l)
    l=re.sub(r'([;,])\s*([.;])',r'\2',l); l=re.sub(r'\|\s*[.;,]\s+','| ',l); l=re.sub(r'(?<=\S)[;,]\s*\|',' |',l)
    l=l.replace('*(struck 2026-10-09)* ','').replace('basis; (*resolved 2026-10-07*); ','basis; ')
    return l
def norm(l):
    l=re.sub(r'~~.*?~~','',l); l=re.sub(r'<a id="[^"]*"></a>','',l); l=cos(l); l=re.sub(r'\]\([^)]*\)','](…)',l)
    l=re.sub(r'^#+\s*','',l.strip()); return re.sub(r'\s+',' ',l).strip()
NEWTXT={os.path.relpath(f,NEW):rd(f) for f in glob.glob(os.path.join(NEW,'**','*.md'),recursive=True)}
newlines={norm(l) for t in NEWTXT.values() for l in t.split('\n')}
# 1 IDs
bib=NEWTXT['03-research-appendix/bibliography.md']+NEWTXT['03-research-appendix/precedent-annex.md']
IDS={b for a,b in re.findall(r'<a id="([a-z0-9-]+)"></a>([A-Z]{2,4}-\d{2,3}[a-z]?)',bib)}
IDRX=re.compile(r'\b([A-Z]{2,4}-\d{2,3}[a-z]?)\b')
oldall=collections.defaultdict(set)
for f in glob.glob(os.path.join(OLD,'**','*.md'),recursive=True)+glob.glob(os.path.join(OLD,'**','*.tsv'),recursive=True):
    for i in IDRX.findall(rd(f)): oldall[i].add(os.path.relpath(f,OLD))
newall=collections.defaultdict(set)
for r,t in NEWTXT.items():
    for i in IDRX.findall(t): newall[i].add(r)
def out_old(i): return any(not f.endswith('phase3-research-appendix-starter.md') for f in oldall[i])
def out_new(i): return any(not (r.startswith('03-research-appendix/bibliography') or r.startswith('03-research-appendix/precedent-annex') or r.endswith('-sources.md')) for r in newall[i])
cited=[i for i in IDS if i in oldall]
miss_any=sorted(i for i in cited if i not in newall)
miss_out=sorted(i for i in cited if out_old(i) and not out_new(i))
print(f'[1] appendix IDs with rows: {len(IDS)}; cited in old corpus: {len(cited)}; missing from new tree: {len(miss_any)} {miss_any}; '
      f'cited outside the appendix before but now only in bibliography/source lists: {len(miss_out)} '+str([(i,sorted(oldall[i])) for i in miss_out]))
# 2 register
O=rd(os.path.join(OLD,'closed-habitat-survival-bible-locked-outline.md')).split('\n')
i0=next(i for i,l in enumerate(O) if l.startswith('## 2.')); i1=next(i for i,l in enumerate(O) if l.startswith('## 3.'))
RR=re.compile(r'\| (L\d+|P0-\d+[a-z]?) \|')
oldrows={RR.match(l)[1]:norm(l) for l in O[i0:i1] if RR.match(l)}
newrows={RR.match(norm(l))[1]:norm(l) for l in NEWTXT['04-decisions/register.md'].split('\n') if RR.match(norm(l))}
rm=[k for k in oldrows if k not in newrows]; df=[k for k in oldrows if k in newrows and oldrows[k]!=newrows[k]]
print(f'[2] register rows old: {len(oldrows)}; present in register.md: {len(oldrows)-len(rm)}; missing: {rm}; text differs: {df}')
# 3 line fidelity
def normk(l): return re.sub(r'\s+',' ',re.sub(r'\]\([^)]*\)','](…)',l.strip()))
hist={normk(re.sub(r'^- \*\*L\d+:\*\* ','',l)) for l in NEWTXT['06-project-log/struck-text-history.md'].split('\n')}
srcs=['closed-habitat-survival-bible-locked-outline.md','README.md']+[os.path.relpath(f,OLD) for f in sorted(glob.glob(os.path.join(OLD,'research','phase*.md')))]\
    +[os.path.relpath(f,OLD) for f in sorted(glob.glob(os.path.join(OLD,'research','browser-pass','*.md')))]\
    +[f for f in sorted(os.listdir(OLD)) if f.endswith('-outline.md') and f!='closed-habitat-survival-bible-locked-outline.md']
STRUCT=re.compile(r'^(\*\*Subsections\*\*|\*\*Key rules\*\*|#{1,2} \d+\. .*|# Closed Habitat Survival Bible — Locked Product Outline)$')
CHH=re.compile(r'^### ((Prep|Crisis) \d+)\. (.*)$')
tot=0; miss=collections.defaultdict(list); expected=collections.Counter()
for s in srcs:
    for n,l in enumerate(rd(os.path.join(OLD,s)).split('\n'),1):
        k=norm(l)
        if not k or k=='---' or not re.search(r'[A-Za-z0-9]',k):
            if '~~' in l and re.search(r'[A-Za-z0-9]',l):
                tot+=1
                if normk(l) not in hist: miss[s].append((n,l[:100]))
            continue
        tot+=1
        if k in newlines or normk(l) in hist: continue
        m=CHH.match(re.sub(r'~~.*?~~','',l).strip())
        if s.endswith('locked-outline.md') and m and norm('# '+m[1]+' — '+m[3]) in newlines: expected['chapter heading → "# <chapter> — <title>"']+=1; continue
        if s.endswith('locked-outline.md') and STRUCT.match(l.strip()): expected['outline label / section heading → file or section title']+=1; continue
        miss[s].append((n,l[:100]))
struck_total=0; struck_miss=[]
for s in srcs:
    if s.startswith('research/browser-pass') or s=='README.md' or s.endswith('phase4-consistency-audit.md') or s.endswith('phase6-long-term-coverage-gaps.md') or (s.endswith('-outline.md') and 'locked' not in s): continue
    for n,l in enumerate(rd(os.path.join(OLD,s)).split('\n'),1):
        if re.search(r'~~.*?~~',l):
            struck_total+=1
            if normk(l) not in hist: struck_miss.append((s,n))
print(f'[4] struck lines in split/cleaned/archived files: {struck_total}; missing from 06-project-log/struck-text-history.md: {len(struck_miss)} {struck_miss[:5]} (whole files moved into 06-project-log keep their struck text in place)')
print(f'[3] old lines checked: {tot}; not found: {sum(len(v) for v in miss.values())}; expected structural replacements: {dict(expected)}')
for s,v in miss.items():
    for n,l in v[:SHOW]: print('   ',s,n,l)
