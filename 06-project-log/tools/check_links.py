#!/usr/bin/env python3
"""Check every relative markdown link (file + #anchor) in the wiki. Usage: python3 check_links.py [ROOT]"""
import os,re,sys,glob
ROOT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','..'))
LINK=re.compile(r'\]\(((?!https?:|mailto:)[^)\s]+)\)')
def slug(h): return re.sub(r'[^\w\- ]','',h.strip().lower()).replace(' ','-')
cache={}
def anchors(p):
    if p not in cache:
        s=open(p,encoding='utf-8').read()
        a=set(re.findall(r'id="([^"]+)"',s))
        a|={slug(re.sub(r'^#+','',l)) for l in s.split('\n') if l.startswith('#')}
        cache[p]=a
    return cache[p]
bad=[];n=0
for f in sorted(glob.glob(os.path.join(ROOT,'**','*.md'),recursive=True)):
    infence=False
    for i,l in enumerate(open(f,encoding='utf-8').read().split('\n'),1):
        if l.startswith('```'): infence=not infence
        if infence: continue
        for m in LINK.finditer(re.sub(r'`[^`]*`','',l)):
            n+=1; t=m[1]; path,_,anc=t.partition('#')
            tgt=os.path.normpath(os.path.join(os.path.dirname(f),path)) if path else f
            if not os.path.exists(tgt): bad.append((os.path.relpath(f,ROOT),i,t,'missing file')); continue
            if anc and tgt.endswith('.md') and anc not in anchors(tgt): bad.append((os.path.relpath(f,ROOT),i,t,'missing anchor'))
print('links checked',n,'broken',len(bad))
for b in bad[:40]: print(*b)
sys.exit(1 if bad else 0)
