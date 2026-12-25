# Sri Lanka on sun and wind: hour-by-hour balance over the weather of 2022-24, then a search for the cheapest mix.
# Standard-library Python. Run: python3 -I model.py weather wind out.json      Prices in 2025 dollars.
import csv,json,sys
from concurrent.futures import ProcessPoolExecutor
SUN,WIND=sys.argv[1],sys.argv[2]
def table(f): return list(csv.DictReader(open(f).read().split('-END HEADER-\n')[1].splitlines()))
def sun(i):
    o=[]
    for r in table(f'{SUN}/n{i}.csv'):
        g=max(0,float(r['ALLSKY_SFC_SW_DWN']));t=float(r['T2M'])+0.03*g
        o.append(g/1000*0.83*(1-0.0035*(t-25)))
    return o
def curve(v): # share of full power for a modern low-wind turbine
    return 0 if v<3 or v>=25 else min(1,((v**3-27)/(11.5**3-27)))
def wind(name,target): # scale NASA's speeds until the yearly yield matches the power company's plan (table 5.6)
    v=[max(0,float(r['WS50M'])) for r in table(f'{WIND}/{name}.csv')];lo,hi=.4,2.5
    for _ in range(25):
        m=(lo+hi)/2
        if sum(curve(x*m) for x in v)/len(v)<target: lo=m
        else: hi=m
    return [curve(x*lo) for x in v],lo
P=[sum(x)/5 for x in zip(*(sun(i) for i in range(1,6)))];N=len(P);YR=N/8760
SITES=[('mannar',.41,.30),('jaffna',.355,.35),('puttalam',.335,.20),('trinco',.27,.15)] # site, plan's yield, our share of turbines
WW=[wind(n,t) for n,t,_ in SITES]
W=[sum(s[2]*w[0][h] for s,w in zip(SITES,WW)) for h in range(N)]
def norm(s): m=sum(s)/24;return [v/m for v in s]
BASE=norm([.74,.71,.69,.69,.73,.86,.95,.93,.97,1.02,1.05,1.07,1.05,1.05,1.05,1.03,1.02,1.03,1.24,1.36,1.32,1.2,1.02,.85])
COOK=norm([.1,.1,.1,.2,1,2.5,2.5,1.2,.8,.8,1.5,2.5,1.8,.7,.5,.6,1,2,3,2.5,1.5,.6,.2,.1])
DAY=norm([.4,.4,.4,.3,.3,.3,.4,.8,1.4,2,2.3,2.4,2.4,2.3,2,1.6,1,.6,.5,.5,.6,.6,.5,.5])
NIGHT=norm([1.5,1.5,1.5,1.4,1.2,.8,.5,.5,.5,.6,.6,.6,.6,.6,.6,.6,.7,.9,1.2,1.4,1.6,1.6,1.6,1.5])
LOSS=.92;G=1.02**8 # share of power that reaches the user; eight years of 2% growth
EV,IND,CK=107.8/3.6*.30/LOSS,18.6/3.6*.8/LOSS,15.9/3.6*.62/LOSS
def load(base,ev=0,ind=0,cook=0,shape=DAY): return [(base*BASE[h]+ev*shape[h]+ind+cook*COOK[h])/8.76 for h in range(24)]
HAVEPV,HAVEW=3.1,.3;HCAP=1.6
def run(L,pv,w,bat,hydro,other=.2,detail=False):
    days=N//24;ob=other/8.76
    res=[L[h%24]-ob-pv*P[h]-w*W[h] for h in range(N)]
    need=[]
    for d in range(days):
        r=res[d*24:d*24+24];need.append(sum(x for x in r if x>0)+.9*sum(x for x in r if x<0))
    hy=hydro*1000/365;soc=bat*.5;un=peak=sp=0;hs=[];us=[]
    fl=.2*hy;wt=[max(fl,x) for x in need];cum=[0]
    for x in wt: cum.append(cum[-1]+x)
    for d in range(days):
        a,b=max(0,d-15),min(days,d+16);q=min(HCAP*24*.9,hy*(b-a)*wt[d]/(cum[b]-cum[a])) # reservoirs move water within a month
        r=res[d*24:d*24+24];lo,hi=-50,60
        for _ in range(22): # shave the highest hours first
            m=(lo+hi)/2;t=0
            for x in r:
                if x>m: t+=min(HCAP,x-m)
            if t>q: lo=m
            else: hi=m
        for x in r:
            y=min(HCAP,max(0,x-hi));x-=y;u=0
            if x<0: c=min(-x,bat/4,(bat-soc)/.95);soc+=c*.95;sp+=-x-c
            else: c=min(x,soc*.95,bat/4);soc-=c/.95;u=x-c;un+=u;peak=max(peak,u)
            if detail: hs.append(y);us.append(u)
    made=(pv*sum(P)+w*sum(W))/YR/1000;T=sum(L)*.365
    return (1-un/YR/1000/T,un/YR/1000,peak,sp/YR/1000/made,hs,us)
def cost(pv,w,bat,peak,pr):
    cp,cw,cb,gr=pr;a=max(0,pv-HAVEPV);b=max(0,w-HAVEW)
    return dict(solar=a*cp/1000,wind=b*cw/1000,battery=bat*cb/1000,grid=(a+b)*gr/1000,backup=max(0,peak-2)*.6) # 2 GW of plants exist; $600/kW for more
PRICE=(750,1300,120,400) # solar, wind, battery $/kWh, grid: five-year averages
def best(job):
    name,L,w,target,hydro,pr=job;memo={}
    def at(pv):
        if pv in memo: return memo[pv]
        lo,hi=0,160
        if run(L,pv,w,hi,hydro)[0]<target: memo[pv]=(1e9,);return memo[pv]
        while hi-lo>1:
            m=(lo+hi)//2
            if run(L,pv,w,m,hydro)[0]<target: lo=m
            else: hi=m
        r=run(L,pv,w,hi,hydro);c=cost(pv,w,hi,r[2],pr);memo[pv]=(sum(c.values()),pv,hi,c,r[:4]);return memo[pv]
    pv,step=3.1,4;b=at(pv)
    while step>=.5:
        moved=False
        for q in (round(pv+step,1),round(pv-step,1)):
            if q>=3.1 and (at(q)[0]<b[0] or b[0]==1e9 and q>pv): b=at(q);pv=q;moved=True;break
        if not moved: step/=2
    t,pv,bat,c,r=b
    return dict(name=name,wind=w,pv=pv,battery=bat,total=round(t,2),cost={k:round(v,2) for k,v in c.items()},need=round(sum(L)*.365,1),met=round(r[0],3),backup_twh=round(r[1],2),peak_gap=round(r[2],2),spill=round(r[3],3))
if __name__=='__main__':
    PS=load(24.0);ALL=load(24.0,EV*G,IND*G,CK*G)
    J=[('power stations',PS,w,.95,6.6,PRICE) for w in (.3,1.3,2.3,3.3,4.3)]+[('all fuels',ALL,w,.95,6.6,PRICE) for w in (.3,2.3,4.3,6.3,8.3,10.3)]
    for n in (.3,4.3): J+=[(f'dear {n}',ALL,n,.95,6.6,(950,1700,160,600)),(f'cheap {n}',ALL,n,.95,6.6,(600,980,85,250)),(f'dry {n}',ALL,n,.95,5.0,PRICE),(f'night {n}',load(24.0,EV*G,IND*G,CK*G,NIGHT),n,.95,6.6,PRICE),(f'99% {n}',ALL,n,.99,6.6,PRICE)]
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(best,J))
    for r in R: print(r['name'].ljust(16),r['wind'],'GW wind | sun',r['pv'],'| battery',r['battery'],'GWh | $',r['total'],r['cost'],'| need',r['need'],'backup TWh',r['backup_twh'],'gap',r['peak_gap'],'spill',r['spill'])
    print('sun yield',round(sum(P)/YR),'wind yield',round(sum(W)/YR/8760,3),'speed scale',[round(w[1],2) for w in WW])
    mon=[int(r['MO'])-1 for r in table(f'{SUN}/n1.csv')];hrs=[mon.count(m) for m in range(12)]
    pick=lambda n,w:next(r for r in R if r['name']==n and r['wind']==w)
    def months(r,L):
        d=run(L,r['pv'],r['wind'],r['battery'],6.6,detail=True);o=[[0]*4 for _ in range(12)]
        for h in range(N//24*24):
            for i,v in enumerate((r['pv']*P[h],r['wind']*W[h],d[4][h],d[5][h])): o[mon[h]][i]+=v/3/1000
        return [[round(x,3) for x in q] for q in o]
    out=dict(results=R,sun_cf=[round(sum(P[h] for h in range(N) if mon[h]==m)/hrs[m],3) for m in range(12)],wind_cf=[round(sum(W[h] for h in range(N) if mon[h]==m)/hrs[m],3) for m in range(12)],
      sun_hour=[round(sum(P[h::24])/(N//24),3) for h in range(24)],wind_hour=[round(sum(W[h::24])/(N//24),3) for h in range(24)],
      months_sun=months(pick('all fuels',.3),ALL),months_both=months(pick('all fuels',4.3),ALL),month_need=[round(sum(ALL)*hrs[m]/24/3/1000,3) for m in range(12)])
    json.dump(out,open(sys.argv[3],'w'),indent=1);print(out['sun_cf'],out['wind_cf'],out['wind_hour'])
