"""One-off restructure script (2026-10-09): old flat corpus -> book/wiki layout.
Kept as the record of the method. To re-run: extract /workspace/endofdays-backup-2026-10-09.tar.gz,
point OLD at the extracted endofdays/ folder and OUT at an empty folder; it needs the old audit regexes
(/tmp/audit/ready4.py at the time). Then run tools/readiness.py, the fill step, check_links.py, check_coverage.py."""
# Build book/wiki layout from /workspace/endofdays (old) into /tmp/wiki/out (new). 2026-10-09.
import re, os, glob, json, collections, shutil, csv
OLD='/workspace/endofdays/'; OUT='/tmp/wiki/out/'
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
R=OLD+'research/'
def rd(p): return open(p,encoding='utf-8').read().split('\n')
def W(rel, text):
    p=OUT+rel; os.makedirs(os.path.dirname(p),exist_ok=True)
    open(p,'w',encoding='utf-8').write(text.rstrip('\n')+'\n')
STRK=re.compile(r'~~.*?~~')
def unstrike(s): return STRK.sub('',s)
HIST=[]   # (src, lineno, original line)
def clean(line, src, ln):
    """Remove struck spans; log original. Return None if nothing meaningful remains."""
    if '~~' not in line or not STRK.search(line): return line
    HIST.append((src, ln, line))
    new=STRK.sub('',line)
    new=re.sub(r'[ \t]{2,}',' ',new).rstrip()
    if not re.search(r'[A-Za-z0-9]', re.sub(r'^\s*([-*]|\d+[a-z]?\.)\s*','',new).replace('|','')): return None
    return new
# ---------- chapters from outline ----------
O=rd(OLD+'closed-habitat-survival-bible-locked-outline.md')
heads=[(i,re.match(r'### ((Prep|Crisis) (\d+))\. (.*)',l)) for i,l in enumerate(O)]
heads=[(i,m) for i,m in heads if m]
CH={}; ORDER=[]
def slug(t):
    t=re.sub(r'\(.*?\)','',t).lower().replace('&','and')
    t=re.sub(r'[^a-z0-9]+','-',t).strip('-')
    return '-'.join(t.split('-')[:6])
for k,(i,m) in enumerate(heads):
    end=heads[k+1][0] if k+1<len(heads) else len(O)
    end=min(end, next((j for j in range(i+1,len(O)) if O[j].startswith('## ')), end))
    name=m[1]; vol=m[2]; n=int(m[3])
    d='01-prep-volume' if vol=='Prep' else '02-crisis-volume'
    fn=f"{vol.lower()}-{n:02d}-{slug(m[4])}.md"
    CH[name]=dict(name=name,vol=vol,n=n,title=m[4],start=i,end=end,path=f'{d}/{fn}')
    ORDER.append(name)
def chkey(c): v,n=c.split(); return (0 if v=='Prep' else 1, int(n))
# refs() copied verbatim from ready.py (audit method)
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
src4=open('/tmp/audit/ready4.py').read()
PRIMARY=eval(re.search(r'PRIMARY=(\{.*?\})\n',src4,re.S)[1])
EXCL={'phase3-index.md','phase2-index.md','phase0-recommended-defaults.md','phase4-consistency-audit.md','phase6-long-term-coverage-gaps.md'}
# ---------- path map old -> new ----------
PMAP={}
ARCH={'closed-habitat-survival-handbook-outline.md','complete-shipboard-handbook-research-outline.md','generation-ship-research-outline.md','occupants-handbook-research-outline.md'}
for f in ARCH: PMAP[f]='_archive/'+f
PMAP['closed-habitat-survival-bible-locked-outline.md']='Home.md'
PMAP['README.md']='Home.md'
for f in ['phase0-recommended-defaults.md','phase1-batch1-index.md','phase1-batch2-index.md','phase2-index.md','phase3-index.md']:
    PMAP['research/'+f]='_archive/'+f
TEMPL={b:'05-tools-templates/'+b.replace('phase1-','') for b in PRIMARY if b.startswith('phase1-')}
for b,p in TEMPL.items(): PMAP['research/'+b]=p
PMAP['research/phase4-consistency-audit.md']='06-project-log/audits/phase4-consistency-audit.md'
PMAP['research/phase6-long-term-coverage-gaps.md']='06-project-log/analyses/phase6-long-term-coverage-gaps.md'
for f in sorted(glob.glob(R+'browser-pass/*.md')): PMAP['research/browser-pass/'+os.path.basename(f)]='06-project-log/browser-pass/'+os.path.basename(f)
PMAP['research/browser-pass-worklist.tsv']='04-decisions/open-gaps.md'
PMAP['research/browser-pass']='06-project-log/_index.md'
SPLIT=[os.path.basename(f) for f in sorted(glob.glob(R+'phase*.md')) if os.path.basename(f) not in EXCL and not os.path.basename(f).startswith('phase1-')]
for b in SPLIT: PMAP['research/'+b]='06-project-log/research-log/'+b
PMAP['research/phase3-research-appendix-starter.md']='03-research-appendix/_index.md'
def relpath(target, frm):
    return os.path.relpath(target, os.path.dirname(frm) or '.').replace(os.sep,'/')
LINK=re.compile(r'\]\(((?!https?:|mailto:|#)[^)\s]+)\)')
UNMAPPED=collections.Counter()
def fixlinks(line, oldfile, newfile):
    def sub(m):
        t=m[1]; anchor=''
        if '#' in t: t,anchor=t.split('#',1); anchor='#'+anchor
        oldabs=os.path.normpath(os.path.join(os.path.dirname(oldfile),t)).replace(os.sep,'/')
        if oldabs.endswith('/') or oldabs in ('.',''): oldabs=''
        if oldabs in PMAP:
            tgt=PMAP[oldabs]
            # anchors into dissolved files are dropped (headings moved)
            keep=anchor if oldabs in ('research/browser-pass/'+os.path.basename(oldabs),) else ''
            return f']({relpath(tgt,newfile)}{keep})'
        if oldabs=='research' : return f']({relpath("06-project-log/research-log/_index.md",newfile)})'
        UNMAPPED[(oldfile,m[1])]+=1
        return m[0]
    return LINK.sub(sub,line)
# ---------- split scored research files into blocks ----------
BLOCKS=[]  # dict(src, ln, lvl, lines, applies, skip, dest)
def blocks_of(b, default):
    L=rd(R+b); out=[]; head=list(default); skip=False
    cur=dict(src=b,ln=1,lvl=0,lines=[],applies=list(default),skip=False)
    for i,l in enumerate(L,1):
        if l.startswith('#'):
            out.append(cur)
            r=refs(unstrike(l)); lvl=len(l)-len(l.lstrip('#'))
            head=sorted(r,key=chkey) if r else (list(default) if lvl<=2 else head)
            skip=bool(re.search(r'Bibliograph|Source checklist|Sources? \(|Citation', l))
            cur=dict(src=b,ln=i,lvl=lvl,lines=[(i,l)],applies=list(head),skip=skip)
        else: cur['lines'].append((i,l))
    out.append(cur)
    return [x for x in out if x['lines'] and any(t.strip() for _,t in x['lines'])]
for b in SPLIT+sorted(TEMPL):
    for x in blocks_of(b, PRIMARY.get(b,[])):
        x['template']= b in TEMPL
        BLOCKS.append(x)
json.dump([dict(src=x['src'],ln=x['ln'],applies=x['applies'],skip=x['skip']) for x in BLOCKS],open('/tmp/wiki/blocks.json','w'))
print('blocks',len(BLOCKS))
# ================= PART 2: destinations =================
def anchor_id(b,ln): return 'src-'+re.sub(r'[^a-z0-9]+','-',b.lower().replace('.md',''))+f'-l{ln}'
APPX='phase3-research-appendix-starter.md'
AL=rd(R+APPX)
def appx_dest(ln):
    # find enclosing ## and ### headings at or before ln
    h2=h3=''
    for i in range(ln-1,-1,-1):
        l=AL[i]
        if not h3 and l.startswith('### '): h3=l
        if l.startswith('## '): h2=l; break
    if not h2: return '03-research-appendix/_index.md'
    if h2.startswith('## III.0'): return '03-research-appendix/_index.md'
    if h2.startswith('## III.1'): return '03-research-appendix/evidence-tables/u1-u8-evidence-stubs.md'
    if h2.startswith('## III.2'):
        if re.match(r'### A[BE]\. ',h3): return '03-research-appendix/precedent-annex.md'
        return '03-research-appendix/bibliography.md'
    if h2.startswith('## III.3'): return '03-research-appendix/evidence-tables/contested-ethics-scenarios.md'
    if h2.startswith('## III.4'): return '03-research-appendix/worksheets/calculation-worksheet-stubs.md'
    if h2.startswith('## III.5'): return '06-project-log/phase-file-map-III5.md'
    if h2.startswith('## III.6'): return '03-research-appendix/citation-durability-notes.md'
    if h2.startswith('## III.7'): return '03-research-appendix/precedent-annex.md'
    return '03-research-appendix/_index.md'
# split appendix III.6 block at the change log
NEWB=[]
for x in BLOCKS:
    if x['src']==APPX and any(t.startswith('**Change log (seed):**') for _,t in x['lines']):
        k=[j for j,(_,t) in enumerate(x['lines']) if t.startswith('**Change log (seed):**')][0]
        # change log runs to the end of its table
        e=k+1
        while e<len(x['lines']) and (x['lines'][e][1].startswith('|') or not x['lines'][e][1].strip() and e<k+3): e+=1
        a=dict(x,lines=x['lines'][:k]); c=dict(x,lines=x['lines'][k:e],ln=x['lines'][k][0],forced='06-project-log/change-log.md'); d=dict(x,lines=x['lines'][e:],ln=x['lines'][e][0] if e<len(x['lines']) else x['ln']+9999)
        NEWB+= [a,c]+([d] if d['lines'] and any(t.strip() for _,t in d['lines']) else [])
    else: NEWB.append(x)
BLOCKS=NEWB
PLACE=[]  # placement notes
for x in BLOCKS:
    b=x['src']; nref=collections.Counter()
    for _,t in x['lines'][1:] if x['lvl'] else x['lines']:
        for c in refs(unstrike(t)): nref[c]+=1
    x['seealso']=[]
    if x.get('forced'): x['dest']=x['forced']; x['kind']='log'
    elif x['template']: x['dest']=TEMPL[b]; x['kind']='template'
    elif b==APPX: x['dest']=appx_dest(x['ln']); x['kind']='appendix'
    elif x['skip']:
        x['dest']='03-research-appendix/evidence-tables/'+b.replace('.md','')+'-sources.md'; x['kind']='sources'
    elif x['applies'] and len(x['applies'])<5:
        prim=[c for c in PRIMARY.get(b,[]) if c in x['applies']] or x['applies']
        x['dest']=CH[prim[0]]['path']; x['kind']='chapter'; x['chapter']=prim[0]
        x['seealso']=[c for c in x['applies'] if c!=prim[0]]
    elif x['applies']:
        x['dest']='06-project-log/research-log/'+b; x['kind']='residue'; x['seealso']=list(x['applies'])
        PLACE.append((b,x['ln'],x['lines'][0][1] if x['lvl'] else '(file preamble)','cross-cutting: applies to '+str(len(x['applies']))+' chapters ('+', '.join(x['applies'][:6])+('…' if len(x['applies'])>6 else '')+') → kept in research log with See-also pointers from each chapter'))
    elif nref and len(nref)<4:
        top=sorted(nref.items(),key=lambda kv:(-kv[1],chkey(kv[0])))[0][0]
        x['dest']=CH[top]['path']; x['kind']='chapter'; x['chapter']=top
        x['seealso']=[c for c in sorted(nref,key=chkey) if c!=top]
        PLACE.append((b,x['ln'],x['lines'][0][1] if x['lvl'] else '(file preamble)',f'no chapter in heading; placed in closest chapter {top} by in-text references'+(f'; See-also from {", ".join(x["seealso"])}' if x['seealso'] else '')))
    else:
        x['dest']='06-project-log/research-log/'+b; x['kind']='residue'; x['seealso']=[c for c in sorted(nref,key=chkey)]
        why='mentions '+str(len(nref))+' chapters (summary/cross-cutting)' if nref else 'no chapter reference (file header / method / summary)'
        PLACE.append((b,x['ln'],x['lines'][0][1] if x['lvl'] else '(file preamble)',why+' → research log page of that file'))
# render a block
def render_block(x, newfile, relevel):
    out=[f"<!-- src: {x['src']} L{x['ln']} | applies: {'; '.join(x['applies'])} | skip: {int(x['skip'])} -->",
         f'<a id="{anchor_id(x["src"],x["ln"])}"></a>','']
    for ln,t in x['lines']:
        t2=clean(t, 'research/'+x['src'], ln)
        if t2 is None: continue
        t2=fixlinks(t2,'research/'+x['src'],newfile)
        if relevel and t2.startswith('#'):
            n=len(t2)-len(t2.lstrip('#')); t2='#'*min(6,n+3)+t2[n:]
        out.append(t2)
    while out and not out[-1].strip(): out.pop()
    out.append('<!-- /src -->'); out.append('')
    return out
print(collections.Counter(x['kind'] for x in BLOCKS), len(PLACE))
# ================= PART 3: write content files =================
FILES=collections.defaultdict(list)   # dest -> list of blocks (in src order)
for x in sorted(BLOCKS,key=lambda x:(x['src'],x['ln'])): FILES[x['dest']].append(x)
IDROW=re.compile(r'^\| ([A-Z]{2,4}-\d{2,3}[a-z]?)\b')
IDFILE={}
def add_id_anchors(lines, rel):
    out=[]
    for t in lines:
        m=IDROW.match(t)
        if m and m[1] not in IDFILE:
            IDFILE[m[1]]=rel; t='| <a id="'+m[1].lower()+'"></a>'+t[2:]
        out.append(t)
    return out
# --- appendix + templates + sources + change log: blocks in order, original heading levels
TITLES={'03-research-appendix/_index.md':'# Volume III — Research Appendix (index)',
 '03-research-appendix/bibliography.md':'# Bibliography — master source list (Vol III §III.2)',
 '03-research-appendix/precedent-annex.md':'# Precedent annex — law, treaty, ruling material (precedent only, never a basis)',
 '03-research-appendix/evidence-tables/u1-u8-evidence-stubs.md':'# Evidence table stubs U1–U8 (Vol III §III.1)',
 '03-research-appendix/evidence-tables/contested-ethics-scenarios.md':'# Contested ethics scenario stubs (Vol III §III.3)',
 '03-research-appendix/worksheets/calculation-worksheet-stubs.md':'# Calculation worksheet stubs (Vol III §III.4)',
 '03-research-appendix/citation-durability-notes.md':'# Citation durability notes (Vol III §III.6)',
 '06-project-log/phase-file-map-III5.md':'# Phase research log pointer (old Vol III §III.5 — historical file map)',
 '06-project-log/change-log.md':'# Change log'}
CONTENT={}
for dest,bl in FILES.items():
    kind=bl[0]['kind']
    if kind in ('chapter','residue'): continue
    lines=[]
    if dest in TITLES: lines.append(TITLES[dest])
    elif kind=='template':
        b=bl[0]['src']; prim=PRIMARY[b]
        lines.append(f'# Tool / template — {b.replace("phase1-","").replace(".md","").replace("-"," ")}')
        lines.append('')
        lines.append('*Primary chapter: '+', '.join(f'[{c}](../{CH[c]["path"]})' for c in prim)+f'. Moved verbatim from `research/{b}` (2026-10-09 restructure); struck text → [struck-text history](../06-project-log/struck-text-history.md).*')
    elif kind=='sources':
        b=bl[0]['src']
        lines.append(f'# Source lists from `{b}`'); lines.append('')
        lines.append(f'*Source/bibliography sections moved from `research/{b}`. Master list: [bibliography](../bibliography.md). Provenance: [research log](../../06-project-log/research-log/{b}).*')
    if dest=='06-project-log/change-log.md':
        lines+=['','*Moved from old Vol III §III.6 "Change log (seed)" (`research/phase3-research-appendix-starter.md`). Older status history: [README history](readme-history.md); phase-by-phase research: [research log](research-log/_index.md).*']
    if dest=='03-research-appendix/precedent-annex.md':
        lines+=['','*Contains old §III.7 and the two whole precedent families AB and AE (moved from the bibliography). Mixed families keep their law rows in [bibliography](bibliography.md); §III.7 lists them. 2026-10-09 standing rule: precedent = "what was tried", never a basis for MUST/SHOULD/MAY.*']
    lines.append('')
    # precedent annex: put III.7 first
    order=bl
    if dest=='03-research-appendix/precedent-annex.md':
        order=sorted(bl,key=lambda x:(0 if any(t.startswith('## III.7') for _,t in x['lines'][:1]) else 1, x['ln']))
    for x in order: lines+=render_block(x,dest,False)
    if dest in ('03-research-appendix/bibliography.md','03-research-appendix/precedent-annex.md'):
        lines=add_id_anchors(lines,dest)
    CONTENT[dest]=lines
# ID anchors for any remaining ID rows in source lists (phase files' own bibliographies) — only if not already anchored
for dest in sorted(CONTENT):
    if dest.startswith('03-research-appendix/evidence-tables/') and dest.endswith('-sources.md'):
        CONTENT[dest]=add_id_anchors(CONTENT[dest],dest)
print('ids anchored',len(IDFILE))
# --- chapter files
PAIR={'Prep 0':['Crisis 0'],'Prep 1':['Crisis 23'],'Prep 2':['Crisis 2'],'Prep 3':['Crisis 7'],'Prep 4':['Crisis 3','Crisis 30'],
'Prep 5':['Crisis 3'],'Prep 6':['Crisis 3','Crisis 29'],'Prep 7':['Crisis 3'],'Prep 8':['Crisis 3'],'Prep 9':['Crisis 7'],'Prep 10':['Crisis 6'],
'Prep 11':['Crisis 16'],'Prep 12':['Crisis 5','Crisis 28'],'Prep 13':['Crisis 10','Crisis 15'],'Prep 14':['Crisis 13'],'Prep 15':['Crisis 7'],
'Prep 16':['Crisis 8','Crisis 9'],'Prep 17':['Crisis 21'],'Prep 18':['Crisis 18'],'Prep 19':['Crisis 17'],'Prep 20':['Crisis 4','Crisis 11','Crisis 14','Crisis 26'],
'Prep 21':['Crisis 26'],'Prep 22':['Crisis 22'],'Prep 23':['Crisis 7'],'Prep 24':['Crisis 1','Crisis 23'],'Prep 25':['Crisis 19','Crisis 20'],
'Prep 26':['Crisis 21'],'Prep 27':['Crisis 24'],'Prep 28':['Crisis 25'],'Prep 29':['Crisis 27'],'Prep 30':['Crisis 7'],'Prep 31':['Crisis 3'],
'Prep 32':['Crisis 31'],'Prep 33':['Crisis 30'],'Prep 34':['Crisis 12']}
INV=collections.defaultdict(list)
for p,cs in PAIR.items():
    for c in cs: INV[c].append(p)
for c in ORDER:
    if c.startswith('Crisis'): PAIR[c]=INV.get(c,[])
TEMPL_BY_CH=collections.defaultdict(list)
for b,p in TEMPL.items():
    for c in PRIMARY[b]: TEMPL_BY_CH[c].append((b,p))
SEEALSO=collections.defaultdict(list)
for x in BLOCKS:
    for c in x.get('seealso',[]):
        SEEALSO[c].append(x)
LABRX=re.compile(r'\b(STRONG|PARTIAL|SPECULATIVE)\b')
RULE=re.compile(r'\s*(-|\d+a?b?\.)\s')
CHMETA={}
def link(c, frm): return f'[{c}]({relpath(CH[c]["path"],frm)})'
for c in ORDER:
    m=CH[c]; P=m['path']; src='closed-habitat-survival-bible-locked-outline.md'
    body=[]
    for ln in range(m['start']+1,m['end']):
        t=clean(O[ln],src,ln+1)
        if t is None: continue
        body.append(fixlinks(t,src,P))
    while body and body[-1].strip() in ('','---'): body.pop()
    purpose=[];subs=[];rules=[];notes=[];state='notes'
    for t in body:
        if t.startswith('**Purpose'): purpose.append(t); state='purpose'; continue
        if t.startswith('**Subsections'):
            state='subs'; q=t.replace('**Subsections**','').strip()
            if q: subs.append(t.strip())
            continue
        if t.startswith('**Key rules'):
            state='rules'
            if t.strip()!='**Key rules**': rules.append(t.strip())
            continue
        if t.startswith('**') : state='notes'
        if state=='purpose' and t.strip(): purpose.append(t); continue
        if state=='purpose' and not t.strip(): state='notes'; continue
        if state=='subs': (subs.append(t) if t.strip() else None); continue
        if state=='rules': (rules.append(t) if t.strip() else None); continue
        if t.strip(): notes.append(t)
    rk=collections.Counter(); rlines=[]; ties=[]
    for t in rules:
        rlines.append(t)
        u=unstrike(t)
        if RULE.match(u) and re.search(r'\b(MUST|SHOULD|MAY)\b',u):
            k=classify_rule(u) if 'classify_rule' in globals() else None
            regs=sorted(set(re.findall(r'\bP0-\d+[a-z]?\b',u)),key=lambda s:(int(re.findall(r'\d+',s)[1]),s))
            labs=list(dict.fromkeys(LABRX.findall(u)))
            st=('MISSION TIEBREAK; ' if 'MISSION TIEBREAK' in u else '')+(', '.join(labs) if labs else ('' if 'MISSION TIEBREAK' in u else 'not labelled in outline'))
            regtxt=', '.join(f'[{r}]({relpath("04-decisions/register.md",P)}#{r.lower()})' for r in regs) if regs else 'none cited'
            rlines.append(f'  - ↳ *register:* {regtxt} · *strength:* {st.rstrip("; ")}')
            if 'MISSION TIEBREAK' in u: ties.append(t)
    CHMETA[c]=dict(purpose=purpose,subs=subs,rules=rlines,notes=notes,ties=ties,
                   ana=next((unstrike(t).replace('**Analog strength:**','').strip() for t in notes if t.startswith('**Analog')),''),
                   unc=next((t for t in notes if t.startswith('**Uncertainty')),''))
# --- compose chapter files (readiness filled later)
VOLNAME={'Prep':'Volume I — Prep (before cut-off only)','Crisis':'Volume II — Crisis (after cut-off only; standalone)'}
def rlog(b,frm): return relpath('06-project-log/research-log/'+b,frm)
for c in ORDER:
    m=CH[c]; P=m['path']; M=CHMETA[c]
    L=[f'# {c} — {m["title"]}','',
       '| Field | Value |','|---|---|',
       f'| Volume | [{VOLNAME[m["vol"]]}](_index.md) |',
       f'| Chapter | {c} |',
       '| Readiness (latest audit, §10 2026-10-09) | {{READINESS:'+c+'}} |',
       '| Matching chapter(s) | '+(' · '.join(link(x,P) for x in PAIR.get(c,[])) or '—')+' |','',
       '## Purpose','']+(M['purpose'] or ['*(no purpose line in outline)*'])+['',
       '## Sections','']+(M['subs'] or ['*(none listed)*'])+['',
       '## Current defaults (Key rules)','',
       '*Rule text as in the locked outline; ↳ line = register rows cited in the rule and the strength label(s) it carries ("not labelled" = the outline gives none).*','']+(M['rules'] or ['*(none)*'])+['',
       '## Outline notes','']+M['notes']+['',
       '## Research jot notes','',
       '*Consolidated verbatim from the phase files (struck text removed → [history]('+relpath('06-project-log/struck-text-history.md',P)+')). Each block keeps a source marker (old file + line) used by the readiness script.*','']
    mine=[x for x in FILES.get(P,[])]
    bysrc=collections.OrderedDict()
    for x in mine: bysrc.setdefault(x['src'],[]).append(x)
    if not mine: L.append('*(no research blocks filed under this chapter — see "See also" below)*'); L.append('')
    for b,xs in bysrc.items():
        L.append(f'### From [`{b}`]({rlog(b,P)})'); L.append('')
        for x in xs: L+=render_block(x,P,True)
    sa=[x for x in SEEALSO.get(c,[])]
    L+=['## See also — research filed elsewhere that also applies here','']
    if sa:
        for x in sa:
            h=x['lines'][0][1].lstrip('#').strip() if x['lvl'] else '(file preamble)'
            h=unstrike(h).strip()[:140]
            L.append(f'- [{x["src"]} L{x["ln"]}: {h}]({relpath(x["dest"],P)}#{anchor_id(x["src"],x["ln"])})')
    else: L.append('- *(none)*')
    L+=['','## Open gaps and tiebreaks','']
    L.append(f'- **Mission tiebreaks in current defaults:** {len(M["ties"])} (listed in [tiebreaks]({relpath("04-decisions/tiebreaks.md",P)}#{c.lower().replace(" ","-")}))')
    if M['unc']: L.append('- '+M['unc'])
    L.append(f'- Open research items and blocked sources: [open gaps]({relpath("04-decisions/open-gaps.md",P)}) (rows naming {c} are listed there).')
    L+=['','## Sources cited','','{{SOURCES:'+c+'}}','','## Related chapters','']
    L.append('- **Matching chapter(s):** '+(' · '.join(link(x,P) for x in PAIR.get(c,[])) or '—'))
    CONTENT[P]=L
# research-log pages (one per split file): provenance + residue
for b in SPLIT:
    dest='06-project-log/research-log/'+b
    L=[f'# Research log — `{b}`','',f'*This phase file was split by chapter in the 2026-10-09 restructure. Original: `research/{b}` (full copy in `/workspace/endofdays-backup-2026-10-09.tar.gz`). Below: where every block went, then blocks that fit no single chapter.*','',
       '| Old line | Heading | Now in |','|---|---|---|']
    for x in [y for y in BLOCKS if y['src']==b]:
        h=unstrike(x['lines'][0][1].lstrip('#').strip())[:100].replace('|','/') if x['lvl'] else '(file preamble)'
        L.append(f'| L{x["ln"]} | {h} | [{x["dest"]}]({relpath(x["dest"],dest)}#{anchor_id(b,x["ln"])}) |')
    L+=['','## Blocks kept here (cross-cutting or no chapter)','']
    res=FILES.get(dest,[])
    if not res: L.append('*(none)*')
    for x in res:
        if x['seealso']: L.append('*Applies to: '+', '.join(link(c,dest) for c in x['seealso'])+'*'); L.append('')
        L+=render_block(x,dest,True)
    CONTENT[dest]=L
print('chapters',len(ORDER),'rlog',len(SPLIT))
# ================= PART 4: outline residue, decisions, front matter =================
OSRC='closed-habitat-survival-bible-locked-outline.md'
SEC={}
idx=[i for i,l in enumerate(O) if l.startswith('## ')]
for k,i in enumerate(idx):
    e=idx[k+1] if k+1<len(idx) else len(O)
    SEC[O[i].split('.')[0].replace('## ','')]=(i,e)
def osec(key, frm, drop_heading=False, strip_rule=True):
    i,e=SEC[key]; out=[]
    for ln in range(i+(1 if drop_heading else 0),e):
        t=clean(O[ln],OSRC,ln+1)
        if t is None: continue
        out.append(fixlinks(t,OSRC,frm))
    while out and out[-1].strip() in ('','---'): out.pop()
    return out
def oprefix(frm):
    out=[]
    for ln in range(0,idx[0]):
        t=clean(O[ln],OSRC,ln+1)
        if t is not None: out.append(fixlinks(t,OSRC,frm))
    while out and out[-1].strip() in ('','---'): out.pop()
    return out
# register with row anchors
def anchor_rows(lines):
    out=[]
    for t in lines:
        m=re.match(r'^\| (L\d+|P0-\d+[a-z]?) \|',t)
        if m: t='| <a id="'+m[1].lower()+'"></a>'+t[2:]
        out.append(t)
    return out
REG=osec('2','04-decisions/register.md')
REG[0]='# Locked decisions register'
CONTENT['04-decisions/register.md']=REG[:1]+['','*Extracted from the locked outline §2 (2026-10-09 restructure). All L-rows (user product locks) and P0-rows (Phase 0 defaults + evidence-based revisions, ER). Struck text removed → [struck-text history](../06-project-log/struck-text-history.md). Each chapter\'s Key rules link here by row ID.*','']+anchor_rows(REG[1:])
UNC=osec('3','04-decisions/uncertainty-register.md'); UNC[0]='# Uncertainty register (outline §3, from Phase 0 §29)'
CONTENT['04-decisions/uncertainty-register.md']=UNC
# front matter
pre=oprefix('00-front-matter/charter.md'); pre[0]='# Project charter & specs'
Lrows=[t for t in REG if re.match(r'^\| L\d+ \|',t)]
CONTENT['00-front-matter/charter.md']=pre+['','*Header moved from the locked outline (status LOCKED 2026-10-06). The outline itself is now split across this wiki: chapters in the volume folders, decisions in [04-decisions](../04-decisions/register.md).*','',
  '## Locked decisions L1–L18 (user product locks)','','*View of the L-rows; the authority copy is the [register](../04-decisions/register.md).*','','| # | Decision | Locked value | Source |','|---|---|---|---|']+Lrows+['',
  '## Writing rules, licence, tone, units','','See [writing workflow](writing-workflow.md), [design rules](design-rules.md) and [how to read](how-to-read.md) §1.4 (units, clock, materials). Licence and credit: header table above and L11.']
h=osec('1','00-front-matter/how-to-read.md'); h[0]='# How to read this book'
regintro=[t for t in REG if t.startswith('Compact register')]
CONTENT['00-front-matter/how-to-read.md']=h+['','### 1.5 Evidence rule, precedent rule and MISSION TIEBREAK','','*Copied from the register preamble (locked outline §2):*','']+regintro+['',
  '- **Precedent rule (2026-10-09):** laws, treaties, rulings, codes, agency rules and religious-authority rulings = "what was tried" only; see [precedent annex](../03-research-appendix/precedent-annex.md).',
  '- **MISSION TIEBREAK:** used where outcome evidence cannot decide; always labelled and carries SPECULATIVE; all listed in [tiebreaks](../04-decisions/tiebreaks.md).',
  '- **Readiness ratings** (READY TO DRAFT / THIN / GAP): see [audit](../06-project-log/audits/phase4-consistency-audit.md) §9–§10 and the [readiness script](../06-project-log/tools/readiness.py).']
d=osec('7','00-front-matter/design-rules.md'); d[0]='# Cross-cutting design rules (outline §7)'; CONTENT['00-front-matter/design-rules.md']=d
w=osec('8','00-front-matter/writing-workflow.md'); w[0]='# Writing & review workflow (outline §8)'; CONTENT['00-front-matter/writing-workflow.md']=w
s11=osec('11','00-front-matter/supersession.md'); s11[0]='# Supersession note — tensions resolved vs prior outlines (outline §11)'
s11=[x for t in s11 for x in ([t,'','*(2026-10-09: those files are now in [_archive](../_archive/_index.md); old §10 map → [outline residue](../06-project-log/outline-residue.md).)*'] if 'retained for history under the paths in §10.' in t else [t])]
CONTENT['00-front-matter/supersession.md']=s11
CONTENT['00-front-matter/_index.md']=['# Front matter','','- [Project charter & specs](charter.md) — header, locked decisions L1–L18, licence, tone, units',
 '- [How to read](how-to-read.md) — [E]/[T]/[S], MUST/SHOULD/MAY, STRONG/PARTIAL/SPECULATIVE, units, precedent rule, MISSION TIEBREAK',
 '- [Design rules](design-rules.md)','- [Writing workflow](writing-workflow.md)','- [Supersession note](supersession.md)','','Back to [Home](../Home.md).']
# outline residue: §9 queue, §10 old file map, §6 structure goes to appendix index
q=osec('9','06-project-log/outline-residue.md'); f10=osec('10','06-project-log/outline-residue.md')
CONTENT['06-project-log/outline-residue.md']=['# Outline residue (historical sections of the locked outline)','','*Old §9 and §10 of the locked outline. §10 paths are pre-restructure; see [old-to-new file map](old-to-new-file-map.md).*','']+q+['']+f10
s6=osec('6','03-research-appendix/_index.md')
CONTENT['03-research-appendix/_index.md']=CONTENT['03-research-appendix/_index.md'][:1]+['',
 '## Contents','','- [Bibliography](bibliography.md) — master source list, families A–AT (AB, AE → precedent annex)',
 '- [Precedent annex](precedent-annex.md)','- Evidence tables: [U1–U8 stubs](evidence-tables/u1-u8-evidence-stubs.md) · [contested ethics scenarios](evidence-tables/contested-ethics-scenarios.md) · per-phase source lists (below)',
 '- Worksheets: [calculation worksheet stubs](worksheets/calculation-worksheet-stubs.md)','- [Citation durability notes](citation-durability-notes.md)','']+ \
 ['Per-phase source lists:','']+[f'- [{os.path.basename(p)}]({relpath(p,"03-research-appendix/_index.md")})' for p in sorted(CONTENT) if p.endswith('-sources.md')]+['',
 '---','','## Planned structure (locked outline §6)','']+s6[1:]+['','---','','## Starter preamble (old research appendix starter header + §III.0)','']+CONTENT['03-research-appendix/_index.md'][1:]
# volume scope lines
def scope(sec):
    i,e=SEC[sec]; first=next(j for j in range(i,e) if O[j].startswith('### '))
    return [t for t in (clean(O[j],OSRC,j+1) for j in range(i+1,first)) if t is not None and t.strip() not in ('','---')]
SCOPE={'Prep':scope('4'),'Crisis':scope('5')}
print('part4 ok')
# ================= PART 5: whole-file moves, decisions views, logs, navigation =================
def move_whole(oldrel, newrel, title_note=None):
    L=rd(OLD+oldrel); out=[]
    if newrel.startswith('_archive/'):
        for i,t in enumerate(L,1):
            if STRK.search(t): HIST.append((oldrel+' (archived verbatim → '+newrel+')',i,t))
    for t in L: out.append(fixlinks(t,oldrel,newrel))
    if title_note: out=[out[0],'',title_note,'']+out[1:]
    CONTENT[newrel]=out
for f in ARCH: move_whole(f,'_archive/'+f,'*Archived 2026-10-09 (superseded outline; history only). Current authority: [Home](../Home.md).*')
for f in ['phase0-recommended-defaults.md','phase1-batch1-index.md','phase1-batch2-index.md','phase2-index.md','phase3-index.md']:
    move_whole('research/'+f,'_archive/'+f,'*Archived 2026-10-09 restructure (verbatim; struck text kept). Superseded by the register / Home. Old research paths inside are pre-restructure — see [old-to-new file map](../06-project-log/old-to-new-file-map.md).*')
move_whole('research/phase4-consistency-audit.md','06-project-log/audits/phase4-consistency-audit.md','*Moved verbatim 2026-10-09 (audit history incl. struck text). Readiness script for the new layout: [tools/readiness.py](../tools/readiness.py).*')
move_whole('research/phase6-long-term-coverage-gaps.md','06-project-log/analyses/phase6-long-term-coverage-gaps.md','*Moved verbatim 2026-10-09 (gap analysis; not decision evidence — excluded from readiness scoring as before).*')
for f in sorted(glob.glob(R+'browser-pass/*.md')):
    b=os.path.basename(f); move_whole('research/browser-pass/'+b,'06-project-log/browser-pass/'+b)
move_whole('README.md','06-project-log/readme-history.md','*Old README (status history, verbatim incl. struck text), replaced by [Home](../Home.md) on 2026-10-09.*')
CONTENT['_archive/_index.md']=['# Archive','','Superseded material kept for history (verbatim).','']+[f'- [{os.path.basename(p)}]({os.path.basename(p)})' for p in sorted(CONTENT) if p.startswith('_archive/') and not p.endswith('_index.md')]+['','Back to [Home](../Home.md).']
# --- open gaps
og=['# Open gaps — unresearched items and blocked sources','','*Merged 2026-10-09 from `research/browser-pass-worklist.tsv` (all rows), chapter uncertainty lines, and the Phase 6 / 6b unresearched and blocked lists. Lists are copies; the originals stay in their chapters / logs (linked).*','',
    '## 1. Browser-pass worklist (blocked or not-yet-verbatim sources)','','| ID | Title | URL | Box status 2026-10-09 | Needed for | What to capture |','|---|---|---|---|---|---|']
WL=list(csv.reader(open(R+'browser-pass-worklist.tsv',encoding='utf-8'),delimiter='\t'))
for r in WL[1:]:
    if not r: continue
    r=r+['']*(6-len(r))
    nf=r[4]; chs=sorted(refs(nf),key=chkey)
    nf2=nf+(' → '+', '.join(link(c,'04-decisions/open-gaps.md') for c in chs) if chs else '')
    og.append('| '+' | '.join(x.replace('|','/') for x in [r[0],r[1],r[2],r[3],nf2,r[5]])+' |')
og+=['','## 2. Chapter uncertainty lines (outline)','','| Chapter | Uncertainty |','|---|---|']
for c in ORDER:
    u=CHMETA[c]['unc'].replace('**Uncertainty:**','').strip()
    if u: og.append(f'| {link(c,"04-decisions/open-gaps.md")} | {u.replace("|","/")} |')
og+=['','See also the [uncertainty register](uncertainty-register.md).','']
def copy_section(b, start_pat, title):
    L=rd(R+b); out=[]; on=False; lvl=0
    for i,t in enumerate(L,1):
        if t.startswith('#'):
            n=len(t)-len(t.lstrip('#'))
            if on and n<=lvl: break
            if re.search(start_pat,t): on=True; lvl=n; continue
        if on:
            t2=clean(t,'research/'+b,i) if '~~' in t else t
            if t2 is not None: out.append(fixlinks(t2,'research/'+b,'04-decisions/open-gaps.md'))
    while out and not out[-1].strip(): out.pop()
    return [f'## {title}','']+out+['']
og+=copy_section('phase6-new-chapters-jots.md',r'^## Still unresearched','3. Still unresearched after Phase 6b (copy; original in the new-chapter jots, now split into Prep 29–34 / Crisis 27–31 research blocks)')
og+=copy_section('phase6-new-chapters-jots.md',r'^## Blocked or limited sources','4. Blocked or limited sources, Phase 6b (copy)')
L6=rd(R+'phase6-long-term-coverage-gaps.md'); i0=next(i for i,t in enumerate(L6) if t.startswith('## 3.')); i1=next(i for i,t in enumerate(L6) if t.startswith('## 4.'))
og+=['## 5. Searched and not found — Phase 6 gap analysis (copy; original in [analyses](../06-project-log/analyses/phase6-long-term-coverage-gaps.md))','']+[fixlinks(t,'research/phase6-long-term-coverage-gaps.md','04-decisions/open-gaps.md') for t in L6[i0+1:i1] if t.strip()!='---']
og+=['','## 6. Rows not counted in the bibliography (blocked / secondary-cited)','','See "Still not counted" rows in [bibliography counts](../03-research-appendix/bibliography.md) (25 rows as of 2026-10-09).']
CONTENT['04-decisions/open-gaps.md']=og
HIST_DEDUP=list(dict.fromkeys(HIST))
print('part5a ok', len(HIST_DEDUP))
# --- tiebreaks (scan chapter files + register)
tb=['# Mission tiebreaks — all items in one list','','*Every line in the chapter files (current defaults + research jot notes) and the register that carries **MISSION TIEBREAK** (struck text excluded). Each tiebreak is labelled and carries SPECULATIVE by rule. Generated 2026-10-09; regenerate with the build script.*','']
tot=0
for c in ORDER:
    P=CH[c]['path']; items=[]; sec=''
    for t in CONTENT[P]:
        if t.startswith('## '): sec=t[3:]
        if 'MISSION TIEBREAK' in t and sec in ('Current defaults (Key rules)','Research jot notes'):
            items.append((sec,t.strip()))
    tb+=[f'<a id="{c.lower().replace(" ","-")}"></a>','',f'## {c} — {CH[c]["title"]}','',f'*{len(items)} line(s). Chapter: {link(c,"04-decisions/tiebreaks.md")}*','']
    for sec,t in items:
        tb.append(f'- ({"default" if sec.startswith("Current") else "jot"}) '+re.sub(r'^[-*]\s+','',t))
    tb.append(''); tot+=len(items)
regt=[t for t in CONTENT['04-decisions/register.md'] if 'MISSION TIEBREAK' in t and t.startswith('| ')]
tb+=['<a id="register"></a>','','## Register rows carrying MISSION TIEBREAK','',f'*{len(regt)} row(s); see [register](register.md).*','']+['- '+re.sub(r'<a id="[^"]*"></a>','',t.split('|')[1]).strip()+' — '+t.split('|')[2].strip() for t in regt]
CONTENT['04-decisions/tiebreaks.md']=tb
CONTENT['04-decisions/_index.md']=['# Decisions','','- [Register](register.md) — all L / P0 rows and evidence-based revisions','- [Mission tiebreaks](tiebreaks.md)','- [Open gaps](open-gaps.md) — unresearched items, blocked sources (worklist merged)','- [Uncertainty register](uncertainty-register.md)','','Back to [Home](../Home.md).']
# --- struck-text history
sh=['# Struck-text history','','*Every line that carried struck (superseded) text when the corpus was restructured on 2026-10-09. The chapter, register and appendix files show the current text only; the full original line is kept here with its old file and line number. Whole files moved verbatim (audit, archive, browser-pass, README history) keep their struck text in place and are not repeated here.*','']
cur=None
for s_,ln,t in sorted(set(HIST),key=lambda x:(x[0],x[1])):
    if s_!=cur: sh+=['',f'## `{s_}`','']; cur=s_
    sh.append(f'- **L{ln}:** '+fixlinks(t.strip(),s_.split(' (')[0],'06-project-log/struck-text-history.md'))
CONTENT['06-project-log/struck-text-history.md']=sh
# --- placement notes
pn=['# Placement notes','','*Blocks that did not map to exactly one chapter by their heading (2026-10-09 restructure). Rule used: heading names 1–4 chapters → first named chapter (the file\'s primary chapter wins), others get See-also links; ≥5 chapters → research log page + See-also from each; no heading chapter but 1–3 chapters named in the text → the most-named chapter; otherwise → that file\'s research log page. Source-list sections → `03-research-appendix/evidence-tables/<file>-sources.md`.*','',
    '| Old file | Line | Heading | Decision |','|---|---|---|---|']
for b,ln,h,why in PLACE:
    pn.append(f'| {b} | [L{ln}]({relpath("06-project-log/research-log/"+b,"06-project-log/placement-notes.md")}) | {unstrike(h.lstrip("#").strip())[:110].replace("|","/")} | {why.replace("|","/")} |')
pn+=['','## Other placements','','- Locked outline §1 → [how to read](../00-front-matter/how-to-read.md); §2 → [register](../04-decisions/register.md) (+ L-row view in [charter](../00-front-matter/charter.md)); §3 → [uncertainty register](../04-decisions/uncertainty-register.md); §4–§5 chapter blocks → chapter files; §6 → [appendix index](../03-research-appendix/_index.md); §7 → [design rules](../00-front-matter/design-rules.md); §8 → [writing workflow](../00-front-matter/writing-workflow.md); §9–§10 → [outline residue](outline-residue.md); §11 → [supersession](../00-front-matter/supersession.md).',
 '- Research appendix starter: III.0 → appendix index; III.1 → evidence-tables/u1-u8; III.2 → bibliography (families AB, AE → precedent annex); III.3 → evidence-tables/contested-ethics-scenarios; III.4 → worksheets; III.5 → [phase-file map](phase-file-map-III5.md); III.6 → citation-durability-notes except the change log → [change log](change-log.md); III.7 → precedent annex.',
 '- Prep↔Crisis "matching chapter" links are a navigation judgment made in this restructure (titles/topics), not a content claim.',
 '- `phase0-recommended-defaults.md` archived: its accepted defaults live in the register (P0 rows); it was already excluded from readiness scoring.',
 '- Phase indexes (phase1 batch indexes, phase2-index, phase3-index) archived; current status lives in [Home](../Home.md).']
CONTENT['06-project-log/placement-notes.md']=pn
# --- old-to-new map
om=['# Old-to-new file map (2026-10-09 restructure)','','| Old path | New location |','|---|---|']
for k in sorted(PMAP):
    v=PMAP[k]; note=' (split by chapter; this page lists where each block went)' if k.startswith('research/') and os.path.basename(k) in SPLIT else ''
    om.append(f'| `{k}` | [{v}]({relpath(v,"06-project-log/old-to-new-file-map.md")}){note} |')
om+=['','Locked outline chapters: each `### Prep N.` / `### Crisis N.` block → its chapter file. Backup of the old tree: `/workspace/endofdays-backup-2026-10-09.tar.gz`.']
CONTENT['06-project-log/old-to-new-file-map.md']=om
CONTENT['06-project-log/research-log/_index.md']=['# Research log by phase','','*One page per split phase file: provenance table (where each block went) and any cross-cutting blocks kept here.*','']+\
  [f'- [{b}]({b})' for b in SPLIT]+['','Whole files: [phase4 consistency audit](../audits/phase4-consistency-audit.md) · [phase6 long-term coverage gaps](../analyses/phase6-long-term-coverage-gaps.md) · archived indexes in [_archive](../../_archive/_index.md).']
CONTENT['06-project-log/_index.md']=['# Project log','','- [Change log](change-log.md)','- [Research log by phase](research-log/_index.md)','- Audits: [phase4 consistency + readiness audit](audits/phase4-consistency-audit.md) (§9–§10 = latest ratings)','- Analyses: [phase6 long-term coverage gaps](analyses/phase6-long-term-coverage-gaps.md)',
 '- Browser-pass results: '+' · '.join(f'[{os.path.basename(p)}]({p[len("06-project-log/"):]})' for p in sorted(CONTENT) if p.startswith('06-project-log/browser-pass/')),
 '- [Struck-text history](struck-text-history.md)','- [Placement notes](placement-notes.md)','- [Old-to-new file map](old-to-new-file-map.md)','- [Outline residue (§9–§10)](outline-residue.md)','- [Phase-file map (old III.5)](phase-file-map-III5.md)','- [README history](readme-history.md)',
 '- Tools: [readiness.py](tools/readiness.py) · [check_links.py](tools/check_links.py) · [check_coverage.py](tools/check_coverage.py) · [build.py](tools/build.py)','','Back to [Home](../Home.md).']
CONTENT['05-tools-templates/_index.md']=['# Tools & templates (Phase 1 outputs)','']+[f'- [{os.path.basename(p)}]({os.path.basename(p)}) — primary chapter: '+', '.join(link(c,"05-tools-templates/_index.md") for c in PRIMARY[b]) for b,p in sorted(TEMPL.items())]+['','Back to [Home](../Home.md).']
# related chapters: add text refs + templates (append to chapter files)
for c in ORDER:
    P=CH[c]['path']; txt='\n'.join(CHMETA[c]['purpose']+CHMETA[c]['subs']+CHMETA[c]['rules']+CHMETA[c]['notes'])
    rr=sorted(refs(unstrike(txt))-{c},key=chkey)
    CONTENT[P].append('- **Referenced in this chapter\'s outline text:** '+(' · '.join(link(x,P) for x in rr) or '—'))
    tt=TEMPL_BY_CH.get(c,[])
    CONTENT[P].append('- **Tools / templates:** '+(' · '.join(f'[{os.path.basename(p)}]({relpath(p,P)})' for b,p in tt) or '—'))
    CONTENT[P].append(f'- **Volume index:** [{CH[c]["vol"]} volume](_index.md) · [Home]({relpath("Home.md",P)})')
# volume indexes
for vol,d in (('Prep','01-prep-volume'),('Crisis','02-crisis-volume')):
    L=[f'# {VOLNAME[vol]} — contents','']+SCOPE[vol]+['','| # | Chapter | Readiness | Matching chapter(s) |','|---|---|---|---|']
    for c in ORDER:
        if CH[c]['vol']!=vol: continue
        L.append(f'| {CH[c]["n"]} | [{CH[c]["title"]}]({os.path.basename(CH[c]["path"])}) | {{{{RATING:{c}}}}} | '+(' · '.join(link(x,d+'/_index.md') for x in PAIR.get(c,[])) or '—')+' |')
    L+=['','{{TOTALS:'+vol+'}}','','Back to [Home](../Home.md).']
    CONTENT[d+'/_index.md']=L
# --- Home + README
st=[t for t in rd(OLD+'README.md') if t.startswith('**Product:**')]
CONTENT['Home.md']=['# Closed Habitat Survival Bible — wiki home','',
 '*Real-life contingency handbook for restarting a generation cut off from Earth\'s life-support systems — not fiction (L1). Three volumes: **Prep** (before cut-off only), **Crisis** (after cut-off only, standalone), **Research Appendix** (evidence; not needed for day-one ops). Open, free-to-adapt licence; anonymous / project credit (L11). Jot-note research stage; no chapter prose drafted yet.*','']+st+['',
 '## How to navigate','',
 '| Folder | What is in it |','|---|---|',
 '| [00-front-matter](00-front-matter/_index.md) | Charter, locked decisions L1–L18, how to read (tags, keywords, strength labels, precedent rule, MISSION TIEBREAK), design rules, writing workflow |',
 '| [01-prep-volume](01-prep-volume/_index.md) | Volume I — one file per chapter, Prep 0–34 |',
 '| [02-crisis-volume](02-crisis-volume/_index.md) | Volume II — one file per chapter, Crisis 0–31 |',
 '| [03-research-appendix](03-research-appendix/_index.md) | Bibliography (all appendix IDs), precedent annex, evidence tables, worksheets |',
 '| [04-decisions](04-decisions/_index.md) | Register (L / P0 rows), mission tiebreaks, open gaps, uncertainty register |',
 '| [05-tools-templates](05-tools-templates/_index.md) | Tear sheet, BOM starters, skill matrices, fission charter, intoxicants template, quiet-hours schedule, gravity callouts |',
 '| [06-project-log](06-project-log/_index.md) | Change log, audits, research log by phase, browser-pass results, struck-text history, placement notes, scripts |',
 '| [_archive](_archive/_index.md) | Superseded outlines, Phase 0 defaults, old phase indexes |','',
 'Every chapter file has the same parts: purpose · readiness · sections · current defaults (with register row and strength) · outline notes · research jot notes (by source file) · see-also · open gaps and tiebreaks · sources cited · related chapters.','',
 '## Status (2026-10-09)','',
 '- Readiness (precedent excluded; decision cap; audit §10): {{TOTALS:All}}',
 '- Bibliography: 715 rows / 690 verified / 25 not counted; 0 invented citations ([counts](03-research-appendix/bibliography.md)).',
 '- Latest work: Phase 6b — Prep 29–34 and Crisis 27–31 added (register P0-28 / P0-28a). History: [change log](06-project-log/change-log.md) · [old README status](06-project-log/readme-history.md).',
 '- Next: see [open gaps](04-decisions/open-gaps.md).','',
 '## Volume I — Prep','']
for vol in ('Prep','Crisis'):
    if vol=='Crisis': CONTENT['Home.md']+=['','## Volume II — Crisis','']
    for c in ORDER:
        if CH[c]['vol']==vol: CONTENT['Home.md'].append(f'- [{c} — {CH[c]["title"]}]({CH[c]["path"]}) — {{{{RATING:{c}}}}}')
CONTENT['Home.md']+=['','## Volume III — Research Appendix','','- [Appendix index](03-research-appendix/_index.md) · [Bibliography](03-research-appendix/bibliography.md) · [Precedent annex](03-research-appendix/precedent-annex.md)']
CONTENT['README.md']=['# Closed Habitat Survival Bible','','Start at **[Home.md](Home.md)** (wiki home: navigation, status, every chapter).','','Restructured into a book / wiki layout on 2026-10-09; old status page → [06-project-log/readme-history.md](06-project-log/readme-history.md); old paths → [old-to-new file map](06-project-log/old-to-new-file-map.md).']
CONTENT['06-project-log/change-log.md']+=['','## 2026-10-09 — book / wiki restructure','','| Date (EDT) | Entry | Event |','|---|---|---|',
 '| 2026-10-09 | Book / wiki restructure | User asked for a book / wiki file layout. Flat corpus split into Home + 00 front matter, 01 Prep (35 chapter files), 02 Crisis (32 chapter files), 03 research appendix, 04 decisions, 05 tools/templates, 06 project log, _archive. Content moved verbatim (struck text → struck-text history); appendix IDs unchanged; readiness re-scored on the new files = 37 / 29 / 1 (matches audit §10). Backup: `/workspace/endofdays-backup-2026-10-09.tar.gz`. Placement: [placement notes](placement-notes.md); paths: [old-to-new map](old-to-new-file-map.md). |']
for rel,L in CONTENT.items(): W(rel,'\n'.join(L))
json.dump(dict(IDFILE=IDFILE,CH={c:CH[c]['path'] for c in ORDER},UNMAPPED=[list(k)+[v] for k,v in UNMAPPED.items()]),open('/tmp/wiki/meta.json','w'),indent=1)
os.makedirs(OUT+'06-project-log/tools',exist_ok=True)
for t in ('check_links.py','check_coverage.py'): shutil.copy('/tmp/wiki/tools/'+t,OUT+'06-project-log/tools/'+t)
shutil.copy('/tmp/wiki/readiness_tool.py',OUT+'06-project-log/tools/readiness.py')
shutil.copy('/tmp/wiki/build.py',OUT+'06-project-log/tools/build.py')
print('written',len(CONTENT),'unmapped links',sum(UNMAPPED.values()))
