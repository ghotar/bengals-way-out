"""Numbers for the Haber-Bosch explainer, from raw/, data/haber-*.csv and the toolkit's reports in results/haber/. Writes build/haber.json."""
import sys,re,glob;sys.path.insert(0,'build')
from haber import *
W='OWID_WRL';pop=P[W];fed=ow('haber/fed.csv',5)[W];H={}
ys=sorted(y for y in fed if y%5==0 or y==max(fed));H['fed']=[[y,round(pop[y]/1e9,3),round(fed[y]/1e9,3)] for y in ys]
yy=[1800,1850,1900,1910,1920,1930,1940,1950,1960,1970,1980,1990,2000,2010,2020]
H['pace']=[[a,b,round(100*math.log(pop[b]/pop[a])/(b-a),2)] for a,b in zip(yy,yy[1:])]
w=[r for r in csv.DictReader(open('raw/marriage/un-births-deaths.csv')) if r['entity']=='World' and int(r['year'])<=2023]
H['world']=[[int(r['year']),round(float(list(r.values())[3]),1),round(float(list(r.values())[4]),1)] for r in w]
H['early']=[[name[c],region[c],c,round(avg(N[c],1961,1965),2),round(avg(B[c],1961,1965)-avg(D[c],1961,1965),2)] for c in use if avg(N[c],1961,1965) is not None and B[c]]
def coef(f,term):
    for l in open(f'results/haber/{f}.txt'):
        m=re.match(r'\s+'+term+r'\s+(-?[\d.]+)\s+(-?[\d.]+)\s+(-?[\d.]+) to (-?[\d.]+)',l)
        if m: return [float(m[1]),float(m[3]),float(m[4])]
    raise SystemExit(f'no {term} in {f}')
rows=lambda f:int(re.search(r'Rows: (\d+)',open(f'results/haber/{f}.txt').read())[1])
H['test']={k:coef(k,'ln_n')+[rows(k)] for k in('3-growth','4-growth-held','5-births','6-deaths','7-yield')};H['test']['8-reverse']=coef('8-reverse','growth_before')+[rows('8-reverse')]
for v in('no-africa','no-europe','to-1990','after-1990','poorer'): H['test'][v]=coef('sub-'+v,'ln_n')+[rows('sub-'+v)]
L=list(csv.DictReader(open('results/haber/long.csv')));H['long']=[float(r['estimate']) for r in L];H['longci']=[[float(r['low']),float(r['high'])] for r in L];H['longrows']=int(L[0]['rows'])
H['loss']={c:dict(n=[[y,round(N[c][y],1)] for y in range(1980,2011) if y in N[c]],y=[[y,round(Y[c][y],2)] for y in range(1980,2011) if y in Y[c]],c=[[y,round(C[c][y])] for y in range(1980,2011) if y in C[c]],d=[[y,round(D[c][y],1)] for y in range(1980,2011)],b=[[y,round(B[c][y],1)] for y in range(1980,2011)]) for c in('PRK','CUB')}
D2=json.load(open('build/data2.json'));H['birbhum']=next(s['p'] for s in D2['census'] if s['k']=='WB');H['nb']=[s for s in D2['N'] if s['k'] in('WB','BD')]
H['bd']=[[y,round(B['BGD'][y]-D['BGD'][y],1),round(N['BGD'][y],1)] for y in range(1961,2021)]
H['feed']=ow('haber/feed.csv')[W][2024]
json.dump(H,open('build/haber.json','w'),separators=(',',':'))
if __name__=='__main__':
    print({k:v for k,v in H['test'].items()});print('long',min(H['long']),max(H['long']),'all include 0:',all(a<0<b for a,b in H['longci']),H['longrows'])
    print(H['birbhum'],[s['v'][0] for s in H['nb']],[r for r in H['bd'] if r[0] in(1961,1965,1970,1974,1980,1990,2000,2010,2020)]);e=H['early'];f=[r for r in e if r[4]>=20];print(len(e),len(f),sum(r[3]<10 for r in f),[r[0] for r in f if r[3]>=25]);print({c:{k:[a for a in v if a[0] in(1989,1993,1996,1998)] for k,v in H['loss'][c].items()} for c in H['loss']})
