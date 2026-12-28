"""A rough scanner for quantitative verse with macrons: does a line fit a classical metre as it is marked?

    python -m pipeline.scansion works/icaria/text/Ic.xml        the lines that fit no metre, with their quantities

`syl` gives a line's syllables as - (long), u (short), ? (either). It elides, and knows qu, h, x, z, j and a stop with a liquid. A line it
refuses is only a line to look at: it knows no short final -o (agŏ, nēmŏ), no synizesis, no long mihi, and reads broken lines as whole ones."""

import collections
import html
import re
import sys

L='āēīōūȳæœ'; V='aeiouyāēīōūȳæœëïöü'
def syl(line):
    t=html.unescape(line).lower(); t=re.sub(r"[^\wäëïöü ]"," ",t).replace('ǽ','æ'); ws=t.split(); out=[]
    # sounds as (char, kind)
    s=[]
    for w in ws:
        w=re.sub(r'(?<=[qQ])u','',w); w=re.sub(r'ngu(?=['+V+'])','ng',w); w=re.sub(r'\bsu(?=ā[dsv])|\bsu(?=ē[st])|\bsu(?=av)','s',w)
        w=w.replace('x','cs').replace('z','ds').replace('h','')
        w=re.sub(r'(?<=['+V+r'])j(?=['+V+'])','jj',w)
        s.append(w)
    # elision
    r=[]
    for k,w in enumerate(s):
        nx=s[k+1] if k+1<len(s) else ''
        if nx and nx[0] in V:
            m=re.search(r'(au|eu|['+V+r'])m?$',w)
            if m and not (len(w)==1 and w=='ō'):
                if re.fullmatch(r'es|est',nx) : s[k+1]=nx[1:]; 
                else: w=w[:m.start()]
        r.append(w)
    u=' '.join(r); syls=[]; i=0
    idx=[]
    while i<len(u):
        if u[i] in V:
            if u[i:i+2] in('au','eu') and not (u[i:i+2]=='eu' and u[i+2:i+3] in 'sm' and u[i+2:i+3]) : idx.append((i,i+2,True)); i+=2; continue
            idx.append((i,i+1,u[i] in L)); i+=1
        else: i+=1
    for k,(a,b,lng) in enumerate(idx):
        e=idx[k+1][0] if k+1<len(idx) else len(u); c=u[b:e]; cc=c.replace(' ','')
        if lng: q='-'
        elif len(cc)>=2:
            if re.fullmatch(r'[bcdfgpt][rl]',cc) and not re.match(r'[bcdfgpt] ',c): q='?' if not c.startswith(' ') else 'u'
            elif c.startswith(' '): q='?' if cc[0]=='s' else ('u' if re.fullmatch(r'[bcdfgpt][rl]',cc) else '-') 
            else: q='-'
        else: q='u'
        syls.append(q)
    return ''.join(syls)
F='(?:[-?][-?]|[-?][u?][u?])'
M=collections.OrderedDict([('hexameter',F+'{5}[-?][-u?]'),('pentameter',F+'{2}[-?][-?][u?][u?][-?][u?][u?][-u?]'),('hendecasyllable','[-u?][-u?][-?][u?][u?][-?][u?][-?][u?][-?][-u?]'),('sapphic','[-?][u?][-?][-?][-?][u?][u?][-?][u?][-?][-u?]'),('adonic','[-?][u?][u?][-?][-u?]'),
('asclepiad','[-?][-?][-?][u?][u?][-?][-?][u?][u?][-?][u?][-u?]'),('glyconic','[-?][-?][-?][u?][u?][-?][u?][-u?]'),('pherecratean','[-?][-?][-?][u?][u?][-?][-u?]'),
('alcaic11','[-u?][-?][u?][-?][-?][-?][u?][u?][-?][u?][-u?]'),('alcaic9','[-u?][-?][u?][-?][-?][-?][u?][-?][-u?]'),('alcaic10','[-?][u?][u?][-?][u?][u?][-?][u?][-?][-u?]'),
('iambic','(?:(?:[-u?]|[u?][u?])(?:[-?]|[u?][u?])[u?](?:[-?]|[u?][u?])){2,3}'),('iambic trimeter','(?:(?:[-u?]|[u?][u?])(?:[-?]|[u?][u?])[u?](?:[-?]|[u?][u?])){2}(?:[-u?]|[u?][u?])(?:[-?])[u?][-u?]'),('iambic dimeter','(?:[-u?]|[u?][u?])(?:[-?]|[u?][u?])[u?](?:[-?]|[u?][u?])(?:[-u?]|[u?][u?])[-?][u?][-u?]'),('scazon','(?:(?:[-u?]|[u?][u?])(?:[-?]|[u?][u?])[u?](?:[-?]|[u?][u?])){2}[u?][-?][-?][-u?]'),('anapaest','(?:[-?][-?]|[u?][u?][-?]|[-?][u?][u?]){2,4}'),('trochaic','(?:[-?][u?][-?][-u?]){1,3}[-?][u?][-u?]|(?:[-?][u?][-?][-u?]){1,2}')])


def lines(xml):
    """(section, line) of every <l> of a division, without its notes."""
    for section in re.split(r'(?=<div type="section" n=")', xml)[1:]:
        for line in re.findall(r"<l>(.*?)</l>", section, re.S):
            yield re.search(r'n="([^"]+)"', section)[1], re.sub(r"<[^>]+>", "", re.sub(r"<note.*?</note>", "", line, flags=re.S))


def metres(line):
    return [name for name, form in M.items() if re.fullmatch(form, syl(line))]


if __name__ == "__main__":
    for sid, line in lines(open(sys.argv[1], encoding="utf-8").read()):
        if not metres(line):
            print(sid, line, syl(line), sep=" | ")
