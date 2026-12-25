"""Timing, losses of nitrogen and world totals for the Haber-Bosch study. Prints them and writes data/haber-world.json."""
import sys,json,csv,math;sys.path.insert(0,'build')
from haber import *
W='OWID_WRL';pop=P[W];fed=ow('haber/fed.csv',5)[W]
out={}
print('world',[(y,round(pop[y]/1e9,2),round(fed.get(y,0)/1e9,2)) for y in(1800,1850,1900,1925,1950,1975,2000,2023)])
dec=lambda a,b:100*math.log(pop[b]/pop[a])/(b-a)
ys=[1800,1850,1900,1910,1920,1930,1940,1950,1960,1970,1980,1990,2000,2010,2020]
out['pace']=[[a,b,round(dec(a,b),2)] for a,b in zip(ys,ys[1:])];print(out['pace'])
for a,b in((1800,1900),(1900,1950),(1950,2023),(1900,2023)): print(a,b,'added',round((pop[b]-pop[a])/1e9,2),'fed added',round((fed.get(b,0)-fed.get(a,0))/1e9,2),round((fed.get(b,0)-fed.get(a,0))/(pop[b]-pop[a]),3))
q=[(c,avg(B[c],1961,1965)-avg(D[c],1961,1965),avg(N[c],1961,1965)) for c in use if avg(N[c],1961,1965) is not None and B[c]]
f=[x for x in q if x[1]>=20];print('1961-65 with N data',len(q),'growing 2%+',len(f),'of them under 10 kg',sum(x[2]<10 for x in f),'under 25',sum(x[2]<25 for x in f))
pk=[]
for c in use:
    g={y:B[c][y]-D[c][y] for y in range(1950,2021) if y in B[c]};m={y:sum(g[z] for z in range(y-2,y+3))/5 for y in range(1952,2019)};y=max(m,key=m.get);n=avg(N[c],max(1961,y-2),max(1965,y+2));pk.append((c,y,m[y],n))
k=[p for p in pk if p[3] is not None];print('peak natural growth: median year',sorted(p[1] for p in k)[len(k)//2],'N at peak: median',sorted(p[3] for p in k)[len(k)//2],'under 25 kg:',sum(p[3]<25 for p in k),'of',len(k))
print([p for p in pk if p[0] in('IND','BGD','THA','IDN','LKA','CHN','PRK','MEX','EGY')])
print('LOSSES: use of nitrogen down 70% or more within 5 years, from at least 30 kg/ha, 3-year means')
for c in use:
    s={y:avg(N[c],y-1,y+1,2) for y in range(1962,2023)};best=None
    for a in range(1962,2018):
        for b in range(a+2,a+6):
            if s.get(a) and s.get(b) is not None and s[a]>=30 and s[b]<=.3*s[a] and (not best or s[b]/s[a]<best[0]): best=(s[b]/s[a],a,b)
    if best:
        r,a,b=best;h=lambda d,x,y:(lambda v:round(v,1) if v is not None else None)(avg(d[c],x,y));print(' ',name[c],a,b,round(s[a]),round(s[b]),'cal',h(C,a-1,a+1),h(C,b-1,b+1),'deaths',h(D,a-1,a+1),h(D,b-1,b+1),'births',h(B,a-1,a+1),h(B,b-1,b+1),'yield',h(Y,a-1,a+1),h(Y,b-1,b+1))
print('PRK',{y:(round(N['PRK'][y]),C['PRK'].get(y) and round(C['PRK'][y]),round(B['PRK'][y],1),round(D['PRK'][y],1),Y['PRK'].get(y)) for y in range(1988,2006)})
print('CHN',{y:(round(N['CHN'][y]),round(B['CHN'][y]-D['CHN'][y],1)) for y in range(1961,2021,5)})
fd=ow('haber/feed.csv');print('feed',fd[W].get(2022),max(fd[W])if fd[W] else [c for c in fd if len(c)>3])
w=[r for r in csv.DictReader(open('raw/marriage/un-births-deaths.csv')) if r['entity']=='World'];print('world b d',[(r['year'],list(r.values())[3][:5],list(r.values())[4][:5]) for r in w if int(r['year'])%10==0])
json.dump(out,open('data/haber-world.json','w'))
