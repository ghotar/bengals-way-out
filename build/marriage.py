"""Do early marriage and son preference drive population growth? Tests on country data since 1800. Standard library only.
Reads raw/marriage, writes data/marriage-panel.csv, data/births-deaths-long.csv and results/marriage-tests.txt."""
import csv,json,math,random,collections,os,sys
rd=lambda f:csv.DictReader(open('raw/marriage/'+f))
def num(s):
    try: return float(s)
    except (TypeError,ValueError): return None
DD=lambda:collections.defaultdict(dict)
def ow(f,i=3):
    d=DD()
    for r in rd(f):
        v=num(list(r.values())[i])
        if r['code'] and len(r['code'])==3 and v is not None: d[r['code']][int(r['year'])]=v
    return d
name={r['code']:r['entity'] for r in rd('population.csv') if r['code']}
T,U,P,G,E,SR=[ow(f+'.csv') for f in('fertility','child-deaths','population','income','schooling','sex-ratio')]
cont={r['code']:r['owid_region'] for r in rd('un-births-deaths.csv') if r['owid_region']}
UB,UD,MB,MD=ow('un-births-deaths.csv',3),ow('un-births-deaths.csv',4),ow('mitchell-births-deaths.csv',3),ow('mitchell-births-deaths.csv',4)
B,D=DD(),DD()
for c in set(MB)|set(UB):
    for y in set(MB[c])|set(UB[c]):
        b=UB[c].get(y) if y>=1950 else MB[c].get(y);d=UD[c].get(y) if y>=1950 else MD[c].get(y)
        if b and d: B[c][y],D[c][y]=b,d
A=DD()
for r in rd('marriage-age-gapminder.csv'): A[r['geo'].upper()][int(r['time'])]=float(r['age_at_1st_marriage_women'])
for c in A: # a first value repeated exactly at the next date was filled in backwards, not observed
    y=sorted(A[c])
    while len(y)>1 and y[0]<1900 and A[c][y[0]]==A[c][y[1]]: del A[c][y.pop(0)]
for x in json.load(open('raw/marriage/marriage-age-worldbank.json'))[1]:
    c,y,v=x['countryiso3code'],int(x['date']),x['value']
    if v is not None and c in name and not any(abs(y-z)<3 for z in A[c]): A[c][y]=v
def near(d,y,w):
    k=[(abs(z-y),z) for z in d if abs(z-y)<=w]; return d[min(k)[1]] if k else None
def avg(d,y,w):
    v=[d[z] for z in range(y-w,y+w+1) if z in d]; return sum(v)/len(v) if v else None
R=[]
for c in A:
    for y,a in sorted(A[c].items()):
        if y>=1800 and c in name: R.append(dict(code=c,country=name[c],year=y,marriage_age=round(a,2),births=avg(B[c],y,2),deaths=avg(D[c],y,2),children_per_woman=near(T[c],y,2),child_deaths_pct=near(U[c],y,5),income=near(G[c],y,5),schooling=near(E[c],y,5),region=cont.get(c,'')))
def solve(M,v):
    n=len(M);M=[r[:]+[x] for r,x in zip(M,v)]
    for i in range(n):
        q=max(range(i,n),key=lambda z:abs(M[z][i]))
        if abs(M[q][i])<1e-10: raise ZeroDivisionError
        M[i],M[q]=M[q],M[i]
        for j in range(n):
            if j!=i: f=M[j][i]/M[i][i];M[j]=[a-f*b for a,b in zip(M[j],M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
def demean(rows,cols,fes):
    "take out averages by group (country, decade) until nothing is left"
    W=[[r[c] for c in cols] for r in rows]
    for _ in range(200 if len(fes)>1 else 1):
        ch=0
        for f in fes:
            g=collections.defaultdict(list)
            for i,r in enumerate(rows): g[f(r)].append(i)
            for ix in g.values():
                for j in range(len(cols)):
                    m=sum(W[i][j] for i in ix)/len(ix);ch=max(ch,abs(m))
                    for i in ix: W[i][j]-=m
        if ch<1e-9: break
    return W
def reg(rows,y,xs,fes):
    "effect of xs[0] on y; errors clustered by country. Returns effect, low, high, rows, countries"
    rows=[r for r in rows if all(r.get(k) is not None for k in[y]+xs)]
    if len(fes)>1: n=collections.Counter(r['code'] for r in rows);rows=[r for r in rows if n[r['code']]>1]
    W=demean(rows,[y]+xs,fes);K=len(xs);X=[w[1:] for w in W];Y=[w[0] for w in W]
    XX=[[sum(x[i]*x[j] for x in X) for j in range(K)] for i in range(K)];b=solve(XX,[sum(x[i]*v for x,v in zip(X,Y)) for i in range(K)])
    a=solve(XX,[1.]+[0.]*(K-1));s=collections.defaultdict(float)
    for r,x,v in zip(rows,X,Y): s[r['code']]+=sum(p*q for p,q in zip(a,x))*(v-sum(p*q for p,q in zip(b,x)))
    g=len(s);se=math.sqrt(sum(v*v for v in s.values())*g/(g-1));t=1.96+2.4/max(g-1,1)
    return b[0],b[0]-t*se,b[0]+t*se,len(rows),g
dec=lambda r:r['year']//10;co=lambda r:r['code'];cen=lambda r:r['year']//25
for r in R:
    r['lu']=math.log(r['child_deaths_pct']) if r['child_deaths_pct'] else None;r['lg']=math.log(r['income']) if r['income'] else None
    r['ni']=r['births']-r['deaths'] if r['births'] and r['deaths'] else None
    r['srb']=near(SR[r['code']],r['year'],2)
out=[];res={}
def say(*a): out.append(' '.join(str(x) for x in a));print(out[-1])
f=lambda q:f'{q[0]:+.2f} ({q[1]:+.2f} to {q[2]:+.2f}), {q[3]} records, {q[4]} countries'
OLD=[r for r in R if r['year']<1950];NEW=[r for r in R if r['year']>=1950]
say('1. For each year later that women marry:')
def run(k,*a):
    try: res[k]=reg(*a);say('  ',k,f(res[k]))
    except ZeroDivisionError: say('  ',k,'cannot be estimated')
run('births per 1,000 before 1950, same quarter century',OLD,'births',['marriage_age'],[cen])
run('deaths per 1,000 before 1950',OLD,'deaths',['marriage_age'],[cen])
run('natural growth per 1,000 before 1950',OLD,'ni',['marriage_age'],[cen])
run('births before 1950, same quarter century and same world region',OLD,'births',['marriage_age'],[lambda r:(r['region'],cen(r))])
for g in('Asia','North America','Europe'): run('births before 1950, leaving out '+g,[r for r in OLD if r['region']!=g],'births',['marriage_age'],[cen])
run('births before 1950, within country',OLD,'births',['marriage_age'],[co])
run('children per woman since 1950, same decade',NEW,'children_per_woman',['marriage_age'],[dec])
C=['marriage_age','lu','lg','schooling']
run('children per woman since 1950, plus child deaths, income, schooling',NEW,'children_per_woman',C,[dec])
for k in('lu','lg','schooling'): run('children per woman since 1950, holding only '+k,NEW,'children_per_woman',['marriage_age',k],[dec])
run('the same 1022 records, nothing held',[r for r in NEW if None not in(r['lu'],r['lg'],r['schooling'])],'children_per_woman',['marriage_age'],[dec])
BIG=[r for r in NEW if P[r['code']].get(r['year'],0)>1e6]
run('countries over a million people, nothing held',BIG,'children_per_woman',['marriage_age'],[dec]);run('countries over a million people, controls',BIG,'children_per_woman',C,[dec])
for a,b in((1950,1970),(1970,1990),(1990,2020)): run(f'{a} to {b}, controls',[r for r in NEW if a<=r['year']<b],'children_per_woman',C,[dec])
run('children per woman since 1950, within country and decade',NEW,'children_per_woman',C[:1],[co,dec])
run('children per woman since 1950, within country, with controls',NEW,'children_per_woman',C,[co,dec])
run('natural growth since 1950, same decade',NEW,'ni',['marriage_age'],[dec])
run('natural growth since 1950, with controls',NEW,'ni',C,[dec])
run('natural growth since 1950, within country, with controls',NEW,'ni',C,[co,dec])
for nm,q in(('low schooling (under 4 years)',[r for r in NEW if r['schooling'] is not None and r['schooling']<4]),('high schooling (8 or more)',[r for r in NEW if r['schooling'] is not None and r['schooling']>=8])): run('children per woman, '+nm+', same decade, child deaths and income held',q,'children_per_woman',['marriage_age','lu','lg'],[dec])
for g in sorted({r['region'] for r in NEW if r['region']}): run('children per woman, controls, leaving out '+g,[r for r in NEW if r['region']!=g],'children_per_woman',C,[dec])
random.seed(1);q=[r for r in NEW if all(r[k] is not None for k in C+['children_per_woman'])];real=abs(reg(q,'children_per_woman',C,[co,dec])[0]);n=0
by=collections.defaultdict(list)
for r in q: by[r['code']].append(r)
for _ in range(200):
    z=[]
    for v in by.values():
        s=[r['marriage_age'] for r in v];random.shuffle(s);z+=[dict(r,marriage_age=a) for r,a in zip(v,s)]
    n+=abs(reg(z,'children_per_woman',C,[co,dec])[0])>=real
say('   shuffled within countries 200 times: as large',n,'times')
# which came first: change in marriage age against the next change in births, and the reverse
def step(c,w=15):
    ys=sorted(y for y in A[c] if y>=1950);o=[]
    for a,b in zip(ys,ys[1:]):
        if 7<=b-a<=20: o.append((a,b,(A[c][b]-A[c][a])/(b-a)))
    return o
Z=[]
for c in A:
    for a,b,m in step(c):
        t=T[c]
        if c in name and all(y in t for y in(a-10,a,b,b+10)): Z.append(dict(code=c,year=a,dm=m*10,after=t[b+10]-t[b],before=t[a]-t[a-10],now=(t[b]-t[a])/(b-a)*10,level=t[a]))
run('marriage age up one year a decade: change in children per woman in the NEXT ten years',Z,'after',['dm','level'],[dec])
run('... in the ten years BEFORE',Z,'before',['dm','level'],[dec])
say('2. What made populations grow: first ten recorded years against the ten years of fastest natural growth')
S=[]
for c in B:
    ys=sorted(B[c]);
    if not ys or c not in name or near(P[c],1950,3) is None or P[c].get(1950,0)<1e6: continue
    w=[(y,[B[c][z]-D[c][z] for z in range(y,y+10) if z in B[c]]) for y in ys];w=[(y,sum(v)/len(v)) for y,v in w if len(v)>=8]
    if not w: continue
    y0=w[0][0];y1=max((q for q in w if q[0]>=y0),key=lambda q:q[1])[0];m=lambda d,y:avg(d[c],y+5,5)
    S.append((c,name[c],y0,y1,m(B,y0),m(D,y0),m(B,y1),m(D,y1)))
early=[s for s in S if s[2]<=1905 and s[3]-s[2]>=15]
for s in sorted(early,key=lambda s:s[2]): say('  ',s[1],s[2],'to',s[3],f'births {s[4]:.1f} to {s[6]:.1f}, deaths {s[5]:.1f} to {s[7]:.1f}')
say('   deaths fell more than births rose in',sum((s[5]-s[7])>(s[6]-s[4]) for s in early),'of',len(early),'; births were lower or level at the peak in',sum(s[6]<=s[4]+.5 for s in early))
say('   averages: births',round(sum(s[6]-s[4] for s in early)/len(early),1),'deaths',round(sum(s[7]-s[5] for s in early)/len(early),1))
say('3. People in 1950 and 2020 as a multiple of 1800, against marriage age before 1950')
H=[]
for c in A:
    o=[v for y,v in sorted(A[c].items()) if y<1950 and y>=1800]
    if o and c in name and P[c].get(1800,0)>2e5: H.append(dict(code=c,year=1900,m=sum(o)/len(o),l50=math.log(P[c][1950]/P[c][1800]),l20=math.log(P[c][2020]/P[c][1950]),x50=P[c][1950]/P[c][1800],x20=P[c][2020]/P[c][1950]))
for h in sorted(H,key=lambda h:h['m']): say('  ',name[h['code']],round(h['m'],1),'x%.1f by 1950,'%h['x50'],'x%.1f since'%h['x20'])
OLDW=[h for h in H if h['code'] not in('USA','CAN','AUS','NZL')]
for k,l in(('l50','1800 to 1950'),('l20','1950 to 2020')): q=reg(OLDW,k,['m'],[lambda r:1]);res['pop '+l]=q;say('  ',l,'without the four settler countries: each year later marriage',f'{100*(math.exp(q[0])-1):+.1f}% people ({100*(math.exp(q[1])-1):+.1f} to {100*(math.exp(q[2])-1):+.1f}), {q[3]} countries')
for c in('IND','BGD','THA','LKA','IDN','GBR','JPN','CHN'):
    say('  ',name[c],'growth % a year:',{f'{a}-{b}':round(100*math.log(P[c][b]/P[c][a])/(b-a),2) for a,b in((1800,1850),(1850,1900),(1900,1920),(1920,1950),(1950,1980),(1980,2020))},'children per woman 1950',T[c].get(1950),'marriage ages near 1950',{y:v for y,v in A[c].items() if 1940<=y<=1965},'births/deaths 1950',round(UB[c][1950],1),round(UD[c][1950],1),'recorded from',min(B[c]))
say('4. Shocks: years when deaths were 25% or more above the middle of the ten years around, before 1950')
ev=collections.defaultdict(list);tot=lost=yrs=0
for c in B:
    ys=[y for y in B[c] if 1800<=y<1950]
    if len(ys)<40: continue
    med=lambda d,y:sorted(d[c][z] for z in range(y-5,y+6) if z in d[c] and z!=y)[len([z for z in range(y-5,y+6) if z in d[c] and z!=y])//2]
    cr=[y for y in ys if D[c][y]>1.25*med(D,y)];yrs+=len(ys);tot+=len(cr)
    ni=sum(B[c][y]-D[c][y] for y in ys)/len(ys);cf=sum((B[c][y]-(med(D,y) if y in cr else D[c][y])) for y in ys)/len(ys)
    lost+=(cf-ni)*len(ys)
    for y in cr:
        if any(z in cr for z in range(y-5,y)): continue
        for k in range(-5,11):
            if y+k in B[c] and D[c].get(y+k): ev[k].append((B[c][y+k]-med(B,y),D[c][y+k]-med(D,y)))
say('  ',tot,'shock years in',yrs,'country years; growth lost on average',round(lost/yrs,2),'per 1,000 a year')
EV=[[k,round(sum(v[0] for v in ev[k])/len(ev[k]),2),round(sum(v[1] for v in ev[k])/len(ev[k]),2),len(ev[k])] for k in sorted(ev)];say('   year, births, deaths against normal, shocks:',EV)
say('5. Biology: children by age 50 for a woman married throughout, at the highest recorded rates (Hutterites), by age at marriage')
hut=[(15,.300),(20,.550),(25,.502),(30,.447),(35,.406),(40,.222),(45,.061)]
bio=lambda a:sum(q*max(0,l+5-max(a,l)) for l,q in hut);say('  ',{a:round(bio(a),1) for a in(13,15,18,20,22,25,28)})
say('6. Waiting for a son: average children if couples stop at a planned number but go on, up to a limit, until they have a son')
def sons(plan,cap,p=.512): # expected births
    o=plan;q=(1-p)**plan
    for k in range(plan,cap): o+=q;q*=1-p
    return o
SN=[[n,cap,round(sons(n,cap),2)] for n in(1,2,3,4,6) for cap in(6,8) if n<=cap];say('   plan, limit, average:',SN)
os.makedirs('results',exist_ok=True);open('results/marriage-tests.txt','w').write('\n'.join(out)+'\n')
KEEP=['code','country','year','marriage_age','births','deaths','children_per_woman','child_deaths_pct','income','schooling','region']
w=csv.writer(open('data/marriage-panel.csv','w',newline=''),lineterminator='\n');w.writerow(KEEP);w.writerows([[('' if r[k] is None else round(r[k],2) if isinstance(r[k],float) else r[k]) for k in KEEP] for r in sorted(R,key=lambda r:(r['code'],r['year']))])
w=csv.writer(open('data/births-deaths-long.csv','w',newline=''),lineterminator='\n');w.writerow(['code','country','year','births','deaths','source']);w.writerows([[c,name[c],y,round(B[c][y],1),round(D[c][y],1),'Mitchell 2013' if y<1950 else 'UN WPP'] for c in sorted(B) if c in name and B[c] and min(B[c])<1920 for y in sorted(B[c])])
json.dump(dict(res={k:[round(x,3) for x in v] for k,v in res.items()},early=[[s[0],s[1],s[2],s[3]]+[round(x,1) for x in s[4:]] for s in early],H=[[h['code'],name[h['code']],round(h['m'],1),round(h['x50'],2),round(h['x20'],2)] for h in H],ev=EV,bio=[[a,round(bio(a),2)] for a in range(13,36)],sons=SN),open('build/marriage.json','w'),separators=(',',':'))
