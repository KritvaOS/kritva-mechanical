"""Compare KiCad DRC results with the geometry script. usage: drc_compare.py <drc.json> <geometry.json>"""
import json,sys,re,collections
d=json.load(open(sys.argv[1])); g=json.load(open(sys.argv[2])); V=d['violations']
print('kicad',d['kicad_version'],'ignored checks',[x.get('key') or x for x in d['ignored_checks']])
def nets(v): return tuple(sorted(set(re.findall(r'\[([^\]]+)\]',' '.join(i['description'] for i in v['items'])))))
P=collections.Counter(nets(v) for v in V if v['type'] in('shorting_items','tracks_crossing')); Gp=collections.Counter(tuple(sorted(x[1:3])) for x in g['violations'])
print('net pairs in contact: KiCad',len(P),'script',len(Gp),'same pairs',set(P)==set(Gp),'same counts',P==Gp,'| contacts KiCad',sum(P.values()),'script',sum(Gp.values()))
par={}
def f(x):
    par.setdefault(x,x)
    while par[x]!=x: x=par[x]
    return x
for a,b in P: par[f(a)]=f(b)
c=collections.defaultdict(set); [c[f(x)].add(x) for x in list(par)]
S=sorted(c.values(),key=len,reverse=True); print('net groups built from KiCad errors alone:',[len(s) for s in S],'nets',sum(map(len,S))); print('  largest has GND',('GND' in S[0]),'+5V_LOGIC',('+5V_LOGIC' in S[0])); print('  others',[sorted(s) for s in S[1:]])
for t in sorted({v['type'] for v in V}):
    L=[v for v in V if v['type']==t]; print('--',t,len(L),L[0]['severity'],'|',collections.Counter(re.sub(r'[\d.]+','#',v['description']) for v in L).most_common(3)); 
    for v in L[:2 if len(L)>14 else 14]: print('    ',v['description'],[(i['description'],i['pos']) for i in v['items']])
print('unconnected',len(d['unconnected_items'])); print(collections.Counter(nets(v) for v in d['unconnected_items']))
