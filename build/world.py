# Were countries that were crowded in 1950 slower to grow? People per km2 of cropland in 1950 against yearly growth in income per person, 1950-2022.
# Regression with starting income and World Bank region, HC3 errors. Same design as the independent check. Writes build/world.json
import csv,json,math,collections
def L(f,c=None):
    r=collections.defaultdict(dict)
    for x in csv.DictReader(open(f'raw/owid/{f}.csv')):
        k=c or list(x)[3]
        if x[k]: r[x['code']][int(x['year'])]=float(x[k])
    return r
reg={x['id']:x['region']['value'].strip() for x in json.load(open('raw/wb-country.json'))[1] if x['region']['value'].strip()!='Aggregates'}
name={x['id']:x['name'] for x in json.load(open('raw/wb-country.json'))[1]}
g=L('gdp-per-capita-maddison-project-database','gdp_per_capita');p=L('population');c=L('land-use-over-the-long-term','cropland_c')
R=[]
for k in sorted(reg):
    if 1950 in g[k] and 2022 in g[k] and p[k].get(1950,0)>1e6 and c[k].get(1950,0)>0:
        R.append((k,100*p[k][1950]/c[k][1950],100*math.log(g[k][2022]/g[k][1950])/72,math.log(g[k][1950]),reg[k]))
rs=sorted({r[4] for r in R})[1:]
X=[[1,math.log(r[1]),r[3]]+[float(r[4]==q) for q in rs] for r in R];Y=[r[2] for r in R]
def inv(A):
    n=len(A);M=[a[:]+[float(i==j) for j in range(n)] for i,a in enumerate(A)]
    for i in range(n):
        q=max(range(i,n),key=lambda z:abs(M[z][i]));M[i],M[q]=M[q],M[i];d=M[i][i];M[i]=[v/d for v in M[i]]
        for j in range(n):
            if j!=i: f=M[j][i];M[j]=[a-f*b for a,b in zip(M[j],M[i])]
    return [m[n:] for m in M]
def ols(X,Y):
    K=len(X[0]);I=inv([[sum(x[i]*x[j] for x in X) for j in range(K)] for i in range(K)])
    b=[sum(I[i][j]*sum(x[j]*y for x,y in zip(X,Y)) for j in range(K)) for i in range(K)]
    v=0
    for x,y in zip(X,Y):
        Ix=[sum(I[i][j]*x[j] for j in range(K)) for i in range(K)];h=sum(a*q for a,q in zip(x,Ix));e=(y-sum(a*q for a,q in zip(x,b)))/(1-h);v+=(Ix[1]*e)**2
    return b[1],math.sqrt(v)
b,se=ols(X,Y);t=1.985;l=math.log(2)
print(len(R),'countries; points a year per doubling',round(b*l,2),'95%',round((b-t*se)*l,2),round((b+t*se)*l,2))
b2,s2=ols([x[:2] for x in X],Y);print('no controls',round(b2*l,2),round((b2-t*s2)*l,2),round((b2+t*s2)*l,2))
json.dump([[r[0],name[r[0]],round(r[1]),round(r[2],2)] for r in R],open('build/world.json','w'),separators=(',',':'),ensure_ascii=False)
d=sorted(r[1] for r in R);print({r[0]:(round(r[1]),round(r[2],2),sum(z<r[1] for z in d)) for r in R if r[0] in('IND','BGD','IDN','THA','JPN','KOR','EGY')},d[0],d[-1],min(Y),max(Y))
