#!/usr/bin/env python3
"""Readiness scoring on the book/wiki layout (2026-10-09).
Same rules as the audit chain ready4.py -> dec.py -> ready5.py (audit sections 9-10):
- evidence items = table rows / bullets carrying STRONG/PARTIAL/SPECULATIVE inside research blocks
  (marked <!-- src: FILE Lnn | applies: ... | skip: n --> ... <!-- /src -->), processed in original
  file+line order with global de-duplication; chapters = chapters named in the line, else the block's applies list;
- precedent-only items excluded; precedent-only decisions scored SPECULATIVE;
- GAP if E=0 or spec>50 %; READY if E>=3, STRONG>=1, spec<=25 %; else THIN; analog 'gap G1/G2' caps at THIN;
- decision cap: tiebreak + precedent-only key rules >= 1/3 of a chapter's key rules -> not READY.
Uncited MUST/SHOULD/MAY key rules cap the chapter at THIN.
Key-rule lines are counted in the chapter file and every markdown file in its same-stem packet directory.
A line counts only inside a section whose heading is exactly "# Current defaults (Key rules)" or "## Current defaults (Key rules)" (packet files use the level-1 form).
2026-10-09 (P0-30): DL-xx (outcome sources, bibliography §AV–§AW) added to the outcome-ID lists, as DS was before.
2026-10-09 (P0-31): LP-xx, LW-xx, LA-xx, LX-xx, LF-xx, LM-xx (life-support outcome sources, bibliography §AX–§BA) added to the outcome-ID lists, as DL was.
2026-10-09 (P0-32): EA-xx, EB2-xx, EC-xx (emergencies outcome sources, bibliography §BB–§BD) added to the outcome-ID lists, as LP was (EB2 was already matched through EB).
2026-10-29 (P0-33): EV-xx (envelope-regime outcome sources, bibliography §BE) added to the outcome-ID lists, as EA was.
2026-10-29 (P0-34): GS-xx (governance-stability outcome sources, bibliography §BF) added to the outcome-ID lists, as EV was. A key rule that cites GS-xx still counts as outcome when the number on that line is also labelled MISSION TIEBREAK.
Usage: python3 readiness.py [ROOT]   (ROOT defaults to the wiki root two levels up)
"""
import os, sys, re, json, glob, collections
import re, collections
LAWRX=re.compile(r"\bIHR\b|Sphere|\bILO\b|C138|\bCFR\b|U\.?S\.?C\b|Mandela|Bangkok|ICCPR|\bGC ?\d|General Comment|Convention|\bConv\.|Covenant|UNCLOS|GATT|UNHCR|\bIMO\b|MSC\.\d|OSHA|GDPR|Siracusa|\bNIMS\b|\bICS\b|Annex II|Madrid Protocol|Treaty|[Ss]tatute|\bAct\b|Code of Practice|[Rr]egulations?\b|\breg \d|\b[Cc]ourt\b|\bruling|fatwa|responsum|Basic Principles|\bIASC\b|\bCRPD\b|\bCRC\b|Groff|Multani|Meiorin|Dairy Pool|Eweida|R v Taylor|\bOHRC\b|FLTCA|COMAR|\bRCW\b|\bWAC\b|OPNAVINST|HSEEP|USCCB|CCAR|Rabbinical Assembly|legislat|\blawful|\blaws?\b|\blegal|\b(RI|RG|FP|FA|RF)-\d|\bRN-0[1-5]\b|\bRN-09\b|\bES-(0[1-7]|09|1\d|2\d|30)\b|\bCU-(0[5-7]|1[45]|18|2[0-4]|2[6-9]|31|34)\b|\bWH-05\b|\bIL-0\d|\bTD-(0[6-9]|1[0-2]|16|2[4-6])\b|\bTH-(0[1-4]|1[67])\b|\bQE-(01|14)\b|\bDI-(01|03|04|10|11)\b|\bCC-08\b")
OUTRX=re.compile(r"[Ss]tud(y|ies)|\btrials?\b|\bRCT\b|[Cc]ohort|[Mm]eta-analy|[Ss]ystematic review|[Pp]hysiolog|\bdata\b|[Mm]easured|\brates?\b|\bHR\b|\bOR\b|\bAUC\b|[Oo]dds|[Hh]azard ratio|[Dd]ecay|[Ii]ncidence|[Mm]ortality|\bn ?= ?\d|[Ss]urvey of|[Ee]xperiment|[Tt]est data|[Hh]alf-li|\bdose|\bEB-\d|\bTD-(0[1-5]|19|20)\b|\bQE-(0[7-9]|1[0-3])\b|\bFR-\d|\b(EA|EB2|EC|EV|GS|LP|LW|LA|LX|LF|LM|DL|DS|NS|GF|SC|RP|PG|CE|AN|MR|SI|CO|CP|ML|SB|GE|IX|CU-1[0-3]|CU-1[67])-?\d")
GAPRX=re.compile(r'missing|\bgap\b|not found|no (published|study|source|norm|data|habitat)|unknown|not yet|unverified|blocked|still open|not read',re.I)
DECRX=re.compile(r'\b(MUST|SHOULD|MAY)\b')
def unstrike(s): return re.sub(r'~~.*?~~','',s)
def score(blocks, refs, chapters):
    """blocks: iterable of dict(src, ln, applies[list], skip, lines[list of str incl heading]) sorted by (src, ln)."""
    E={c:collections.Counter() for c in chapters}; seen=set()
    for bl in sorted(blocks,key=lambda x:(x['src'],x['ln'])):
        if bl['skip']: continue
        for l in bl['lines']:
            if l.startswith('#'): continue
            l=re.sub(r'<a id="[^"]*"></a>','',l)
            istab=l.startswith('|') and not set(l.strip())<=set('|-: ')
            isbul=re.match(r'\s*[-*] ',l)
            if not (istab or isbul): continue
            if bl['src']=='phase3-research-appendix-starter.md' and re.match(r'\| [A-Z]{2}-\d{2}',l): continue
            u=unstrike(l)
            labs=[x for x in ('SPECULATIVE','PARTIAL','STRONG') if x in u]
            if not labs: continue
            key=re.sub(r'\s+',' ',re.sub(r'\]\([^)]*\)','](...)',u).strip())
            if key in seen: continue
            r=refs(u) or set(bl['applies'])
            if not r: continue
            seen.add(key)
            lab=labs[0]
            if LAWRX.search(u) and not OUTRX.search(u):
                if DECRX.search(u): lab='SPECULATIVE'
                else: continue
            for c in r: E[c][lab]+=1
    return E
OUTID=re.compile(r'\b(EA|EB2|EC|EV|GS|LP|LW|LA|LX|LF|LM|DL|DS|NX|LG|NR|EB|GO|FR|NS|GF|SC|RP|PG|CE|AN|MR|SI|CO|CP|ML|SB|GE|IX|HB|DR|QE-(0[7-9]|1[0-3])|TD-(0[1-5]|19|20))-?\d')
def classify_rule(u):
    if OUTID.search(u) or OUTRX.search(u): return 'outcome'
    if 'MISSION TIEBREAK' in u: return 'tiebreak'
    if LAWRX.search(u): return 'precedent-only'
    return 'uncited'
def rate(Ec, ana, rules):
    E=sum(Ec.values()); S=Ec['STRONG']; X=Ec['SPECULATIVE']; sp=X/E if E else 0
    r='GAP' if (E==0 or sp>0.5) else ('READY TO DRAFT' if (E>=3 and S>=1 and sp<=0.25) else 'THIN')
    if ('gap G1' in ana or 'gap G2' in ana) and r=='READY TO DRAFT': r='THIN'
    n=sum(rules.values()); weak=rules.get('tiebreak',0)+rules.get('precedent-only',0)
    if n and weak/n>=1/3 and r=='READY TO DRAFT': r='THIN'
    if rules.get('uncited',0) and r=='READY TO DRAFT': r='THIN'
    return r
KEY_RULES_H2='## Current defaults (Key rules)'
KEY_RULES_H1='# Current defaults (Key rules)'
def count_key_rules(lines):
    rules=collections.Counter(); on=False
    for t in lines:
        s=t.strip()
        # Level-3+ headings stay inside the open section; only # / ## retarget it.
        if s.startswith('## ') or s==KEY_RULES_H1:
            on=s in (KEY_RULES_H2, KEY_RULES_H1)
            continue
        if not on: continue
        u=unstrike(t)
        if re.match(r'\s*(-|\d+a?b?\.)\s',u) and re.search(r'\b(MUST|SHOULD|MAY)\b',u): rules[classify_rule(u)]+=1
    return rules
def chapter_md_files(chapter_file):
    files=[chapter_file]
    packet=chapter_file[:-3]
    if os.path.isdir(packet):
        files.extend(sorted(glob.glob(os.path.join(packet,'*.md'))))
    return files
ROOT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','..'))
CH={}
for d in ('01-prep-volume','02-crisis-volume'):
    for f in sorted(glob.glob(os.path.join(ROOT,d,'*-[0-9][0-9]-*.md'))):
        L=open(f,encoding='utf-8').read().split('\n')
        m=re.match(r'# ((Prep|Crisis) \d+) — ',L[0]); c=m[1]
        ana=next((unstrike(t).replace('**Analog strength:**','').strip() for t in L if t.startswith('**Analog strength:**')),'')
        rules=collections.Counter()
        for p in chapter_md_files(f):
            lines=L if p==f else open(p,encoding='utf-8').read().split('\n')
            rules.update(count_key_rules(lines))
        CH[c]=dict(file=os.path.relpath(f,ROOT),ana=ana,rules=rules)
def refs(text):
    out=set()
    for m in re.finditer(r'\b(Prep|Crisis)(?: Ch\.?| chapters?)? ?((?:\d+(?:[–-]\d+)?(?:\.\d+)?(?:, ?| ?\+ ?| and |/)?)+)',text):
        vol=m[1]
        for part in re.split(r',|\+| and |/',m[2]):
            part=part.strip().split('.')[0] if '–' not in part else part.strip()
            if not part: continue
            r=re.match(r'(\d+)[–-](\d+)',part)
            if r:
                a,b=int(r[1]),int(r[2])
                if b-a<=12: out|={f'{vol} {x}' for x in range(a,b+1)}
            elif part.isdigit(): out.add(f'{vol} {part}')
    return {x for x in out if x in CH}
MK=re.compile(r'<!-- src: (\S+) L(\d+) \| applies: ([^|]*)\| skip: (\d) -->')
blocks=[]
for f in sorted(glob.glob(os.path.join(ROOT,'**','*.md'),recursive=True)):
    if os.sep+'_archive'+os.sep in f: continue
    cur=None
    for t in open(f,encoding='utf-8').read().split('\n'):
        m=MK.match(t)
        if m:
            cur=dict(src=m[1],ln=int(m[2]),applies=[x.strip() for x in m[3].split(';') if x.strip()],skip=m[4]=='1',lines=[]); continue
        if t.startswith('<!-- /src -->'):
            if cur: blocks.append(cur)
            cur=None; continue
        if cur is not None: cur['lines'].append(t)
key=lambda c:(0 if c.startswith('Prep') else 1,int(c.split()[1]))
order=sorted(CH,key=key)
E=score(blocks,refs,order)
res=[]
for c in order:
    e=E[c]; n=sum(e.values()); r=rate(e,CH[c]['ana'],CH[c]['rules'])
    res.append(dict(ch=c,file=CH[c]['file'],E=n,S=e['STRONG'],P=e['PARTIAL'],X=e['SPECULATIVE'],spec=round(e['SPECULATIVE']/n,3) if n else 0,rules=dict(CH[c]['rules']),rating=r))
os.makedirs(os.path.join(ROOT,'06-project-log','tools'),exist_ok=True)
json.dump(res,open(os.path.join(ROOT,'06-project-log','tools','readiness.json'),'w'),indent=1,ensure_ascii=False)
for x in res: print(f"{x['ch']:10} E={x['E']:3} S/P/X={x['S']}/{x['P']}/{x['X']} spec={x['spec']:.0%} {x['rating']}")
print('blocks',len(blocks),dict(collections.Counter(x['rating'] for x in res)))
