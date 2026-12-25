"""Did Haber-Bosch nitrogen drive population growth? Builds the tables for studies/haber/ from raw/. Standard library only.
Run from this folder: python3 -I build/haber.py, then haber2.py and haber3.py, the studies with the causal toolkit, and haberdata.py"""
import csv,math,collections,json
def num(s):
    try: return float(s)
    except (TypeError,ValueError): return None
def ow(p,i=3):
    d=collections.defaultdict(dict)
    for r in csv.DictReader(open('raw/'+p)):
        v=num(list(r.values())[i]);c=r['code']
        if v is not None and (len(c)==3 or c=='OWID_WRL'): d[c][int(r['year'])]=v
    return d
M='marriage/';name={r['code']:r['entity'] for r in csv.DictReader(open('raw/marriage/population.csv')) if r['code']}
region={r['code']:r['owid_region'] for r in csv.DictReader(open('raw/marriage/un-births-deaths.csv')) if r['owid_region']}
P,U,G,E,B,D=ow(M+'population.csv'),ow(M+'child-deaths.csv'),ow(M+'income.csv'),ow(M+'schooling.csv'),ow(M+'un-births-deaths.csv',3),ow(M+'un-births-deaths.csv',4)
N,NT,Y,C=ow('owid/nitrogen-fertilizer-application-per-hectare-of-cropland.csv'),ow('owid/fertilizer-use-nutrient.csv'),ow('owid/cereal-yield.csv'),ow('haber/cal.csv')
def avg(d,a,b,least=3):
    v=[d[y] for y in range(a,b+1) if y in d]; return sum(v)/len(v) if len(v)>=least else None
def near(d,y,w=5):
    k=[(abs(z-y),z) for z in d if abs(z-y)<=w]; return d[min(k)[1]] if k else None
use=[c for c in N if len(c)==3 and c in region and P[c].get(1965,0)>=1e6]
def row(c,a):
    "one country in the five years from a; what comes before is measured before"
    p=(a-5,a-1);b,d=avg(B[c],a,a+4),avg(D[c],a,a+4);n,n1=avg(N[c],*p),avg(N[c],a,a+4);b0,d0=avg(B[c],*p),avg(D[c],*p)
    inc,u=near(G[c],a-3,2),near(U[c],a-3,2);lg=lambda v:math.log(v) if v else None
    return dict(code=c,country=name[c],region=region[c],period=f'p{a}',growth=b-d if b and d else None,births=b,deaths=d,yield_t=avg(Y[c],a,a+4),calories=avg(C[c],a,a+4),
      n_before=n,ln_n=math.log(1+n) if n is not None else None,ln_n_change=math.log(1+n1)-math.log(1+n) if n is not None and n1 is not None else None,
      growth_before=b0-d0 if b0 and d0 else None,ln_income=lg(inc),ln_child=lg(u),school=near(E[c],a-3,3))
def write(f,R):
    with open(f,'w',newline='') as h:
        w=csv.DictWriter(h,list(R[0]));w.writeheader()
        for r in R: w.writerow({k:'' if v is None else round(v,5) if isinstance(v,float) else v for k,v in r.items()})
R=[row(c,a) for c in use for a in range(1966,2017,5)]
write('data/haber-panel.csv',R)
L=[]
for c in use:
    g=lambda a,b:(lambda x,y:x-y if x and y else None)(avg(B[c],a,b),avg(D[c],a,b));n0,n1=avg(N[c],1961,1965),avg(N[c],2006,2010);r=row(c,1966)
    if None in(g(1961,1965),g(2006,2010),n0,n1): continue
    L.append(dict(code=c,country=name[c],region=region[c],growth_1961=g(1961,1965),n_1961=n0,n_2006=n1,ln_n_rise=math.log(1+n1)-math.log(1+n0),growth_change=g(2006,2010)-g(1961,1965),ln_income=r['ln_income'],ln_child=r['ln_child'],school=r['school'],births_1961=avg(B[c],1961,1965)))
write('data/haber-long.csv',L)
# parts of the panel, for the checks added after the main result was seen; "poorer" leaves out countries at $4,900 a head or more in 1966
inc={r['code']:r['ln_income'] for r in R if r['period']=='p1966'}
SUB={'no-africa':lambda r:r['region']!='Africa','no-europe':lambda r:r['region']!='Europe','to-1990':lambda r:r['period']<'p1991','after-1990':lambda r:r['period']>='p1991','poorer':lambda r:(inc[r['code']] or 0)<8.5}
if __name__=='__main__':
    import os
    os.makedirs('data/haber-parts',exist_ok=True)
    for k,f in SUB.items():
        write(f'data/haber-parts/{k}.csv',[r for r in R if f(r)])
        open(f'studies/haber/sub-{k}.study','w').write(open('studies/haber/3-growth.study').read().replace('data/haber-panel.csv',f'data/haber-parts/{k}.csv'))
    print(len(use),'countries,',len(R),'rows;',len(L),'in the long change')
