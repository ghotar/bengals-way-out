import csv,json,math,collections
R='raw/';C={'WB':'West Bengal','BD':'Bangladesh','JV':'Java','CT':'Central Thailand','NE':'Northeast Thailand'}
NAT={'WB':'IND','BD':'BGD','JV':'IDN','CT':'THA'}
def enc(p,nd=2):
    p=sorted((int(a),float(b)) for a,b in p if b not in('',None))
    p=[(a,round(b,nd) if nd else round(b)) for a,b in p]
    if len(p)>3 and all(p[i+1][0]==p[i][0]+1 for i in range(len(p)-1)): return {'y0':p[0][0],'v':[b for a,b in p]}
    return {'p':p}
main=list(csv.DictReader(open('data/main-page-series.csv')))
def ms(panel,measure,series,geo=None):
    return [(x['year'],x['value']) for x in main if x['panel']==panel and x['measure']==measure and x['series'].startswith(series) and (geo is None or x['geography']==geo)]
D={};out={}
def S(k,p,kind='line',nd=2,name=None):
    d={'k':k,'kind':kind};d.update(enc(p,nd)); 
    if name:d['name']=name
    return d
inc={k:{int(a):float(b) for a,b in ms(n,'income per person','record or estimate')} for k,n in C.items()}
inc2={k:{int(a):float(b) for a,b in ms(n,'income per person','second source')} for k,n in C.items()}
D['income']=[S(k,inc[k].items(),'thin' if k=='NE' else 'line',0) for k in C]
D['income2']=[S(k,inc2[k].items(),'thin' if k=='NE' else 'line',0) for k in C]
D['incproj']=sum([[S(k,[z for z in inc[k].items() if z[0]>=1990],'line',0),S(k,[z for z in ms(C[k],'income per person','projection: trend') if int(z[0])<=2050],'proj',0),S(k,[z for z in ms(C[k],'income per person','projection: opt') if int(z[0])<=2050],'proj2',0)] for k in NAT],[])
cname={'WB':'India','BD':'Bangladesh','JV':'Indonesia','CT':'Thailand'}
def region_nat(m,nd=1):
    r=[]
    for k in NAT:
        nat=ms(C[k],m,'whole country')
        if nat: r.append(S(k,nat,'thin',nd,cname[k]+', whole country'))
        for s in('record: line','record: points'):
            p=ms(C[k],m,s,C[k])
            if p: r.append(S(k,p,'line' if 'line' in s else 'pts',nd))
    return r
D['life']=region_nat('life expectancy at birth');D['u5']=region_nat('deaths before age five');D['literacy']=region_nat('women who can read and write')
D['density']=[S(k,ms(C[k],'farmland density','record or'),'line',0) for k in NAT]
D['densproj']=sum([[S(k,[z for z in ms(C[k],'farmland density','record or') if int(z[0])>=1990],'line',0),S(k,[z for z in ms(C[k],'farmland density','projection') if int(z[0])<=2050],'proj',0)] for k in NAT],[])
D['fert']=[S(k,ms(C[k],'fertilizer','record or'),'line',0) for k in NAT]
D['vote']=[S(k,ms(C[k],'contested vote index (Vanhanen)','record'),'line' if k!='WB' else 'linepts',1,None if k in('WB','BD') else cname[k]) for k in NAT]
D['shared']=[S(k,ms(C[k],'irrigated land using shared surface water','record',{'CT':'Thailand'}.get(k,C[k])),'linepts',1) for k in NAT]
def wb(code): 
    r=collections.defaultdict(list)
    for x in json.load(open(R+f'wb-{code}.json'))[1]:
        if x['value'] is not None: r[x['countryiso3code']].append((int(x['date']),x['value']))
    return r
def wbs(code,nd=1,mul=1): 
    r=wb(code); return [S(k,[(a,b*mul) for a,b in r[i]],'line',nd,cname[k]) for k,i in NAT.items() if r[i]]
for n,c in dict(invest='NE.GDI.TOTL.ZS',exports='NE.EXP.GNFS.ZS',manuf='NV.IND.MANF.ZS',farmjobs='SL.AGR.EMPL.ZS',ans='NY.ADJ.SVNG.GN.ZS',pm='EN.ATM.PM25.MC.M3',cbr='SP.DYN.CBRT.IN',cdr='SP.DYN.CDRT.IN').items(): D[n]=wbs(c)
def ow(f,col=None):
    r=collections.defaultdict(list)
    for x in csv.DictReader(open(R+f'owid/{f}.csv')):
        c=col or list(x)[3]
        if x[c]!='' : r[x['code']].append((int(x['year']),float(x[c])))
    return r
def ows(f,col=None,nd=1,y0=0,y1=3000,mul=1): 
    r=ow(f,col); return [S(k,[(a,b*mul) for a,b in r[i] if y0<=a<=y1],'line',nd,cname[k]) for k,i in NAT.items()]
D['fossil']=ows('fossil-fuels-per-capita',nd=0)
for n,f in dict(N='nitrogen-fertilizer-application-per-hectare-of-cropland',P='phosphate-application-per-hectare-of-cropland',K='potash-fertilizer-application-per-hectare-of-cropland').items(): D[n]=ows(f)
D['riceyield']=ows('rice-yields',nd=2)
# energy vs gdp path
foss=ow('fossil-fuels-per-capita');mad=ow('gdp-per-capita-maddison-project-database','gdp_per_capita')
D['epath']=[]
for k,i in NAT.items():
    a,b=dict(foss[i]),dict(mad[i]); D['epath'].append({'k':k,'name':cname[k],'t':[(y,round(a[y]),round(b[y])) for y in sorted(a) if y in b]})
mix=collections.defaultdict(dict)
for c in('coal','oil','gas'): 
    r=ow('per-capita-energy-stacked',c+'_per_capita_kwh')
    for k,i in NAT.items(): mix[k][c]=enc(r[i],0)
D['mix']=mix
# land use
land=ow('land-area-km');g=ow('land-use-over-the-long-term','grazing_c');cr=ow('land-use-over-the-long-term','cropland_c');u=ow('land-use-over-the-long-term','uopp_c')
D['land']={}
for k,i in NAT.items():
    L=land[i][-1][1]*100; gg,cc,uu=map(dict,(g[i],cr[i],u[i]))
    ys=[y for y in sorted(cc) if y>=1900]
    D['land'][k]=[(y,round(100*cc[y]/L,1),round(100*gg.get(y,0)/L,1),round(100*uu.get(y,0)/L,1)) for y in ys]
D['forest']=[]
for k,n in(('WB','West Bengal'),('BD','Bangladesh'),('CT','Thailand')):
    for s in'ab':
        p=[(x['year'],x['forest_pct_of_area']) for x in csv.DictReader(open('data/forest-cover.csv')) if x['region']==n and x['method_series']==s]
        if p:D['forest'].append(S(k,p,'linepts' if s=='a' else 'linepts2',1,n+(', newer method' if s=='b' else ', older method')))
def fao(f,el,item,unit=None,col='Area',ymax=2024):
    r=collections.defaultdict(list);inv={'India':'WB','Bangladesh':'BD','Indonesia':'JV','Thailand':'CT'}
    for x in csv.DictReader(open(R+'fao/'+f)):
        if x['Element']==el and x.get('Source','FAO TIER 1')=='FAO TIER 1' and x['Item']==item and x['Value']!='' and int(x['Year'])<=ymax and x['Area'] in inv and (not unit or x['Unit']==unit): r[inv[x['Area']]].append((int(x['Year']),float(x['Value'])))
    return r
nb='Environment_Cropland_nutrient_budget.csv'
def fs(r,nd=1): return [S(k,r[k],'line',nd,cname[k]) for k in NAT]
D['nsur']=fs(fao(nb,'Cropland nitrogen per unit area','Nutrient balance'))
a=fao(nb,'Cropland nitrogen per unit area','Mineral fertilizers');b=fao(nb,'Cropland nitrogen per unit area','Input')
D['nshare']=fs({k:[(y,100*v/dict(b[k])[y]) for y,v in a[k]] for k in NAT})
D['ch4']=fs(fao('Emissions_crops.csv','Rice cultivation (Emissions CH4)','Rice'),0)
ir=fao('Inputs_LandUse.csv','Share in Cropland','Land area equipped for irrigation');D['irr']=fs(ir)
D['irr']=[s for s in D['irr'] if s['k']!='BD']+[dict(S('BD',[a for a in ir['BD'] if a[0]<=2018],'line',1,'Bangladesh, to 2018'),nolab=1),S('BD',[a for a in ir['BD'] if a[0]>=2019],'proj2x',1,'Bangladesh, from 2019')]
# demography
dp=list(csv.DictReader(open('data/delta-people-and-land.csv')))
def dl(pl,m,y1=2025): return [(x['year'],x['value']) for x in dp if x['place']==pl and x['measure']==m and int(x['year'])<=y1]
tf=ow('children-per-woman-un')
D['tfr']=[S('WB',dl('West Bengal','children per woman'),'line'),S('BD',dl('Bangladesh','children per woman'),'line')]+[S(k,tf[NAT[k]],'line',2,cname[k]) for k in('JV','CT')]
D['tfrpath']=[]
for s in D['tfr']:
    t={s['y0']+i:v for i,v in enumerate(s['v'])}
    D['tfrpath'].append({'k':s['k'],'t':[(y,round(inc[s['k']][y]),t[y]) for y in sorted(t) if y in inc[s['k']]]})
D['whatif']={k:[S(k,dl(C[k],'people per km2: '+m),kd,0,nm) for m,kd,nm in(('modelled history','line','What happened (model)'),('fertility never fell','proj','If births had never fallen'),('death rates stuck at 1950','proj2','If death rates had stayed at 1950 levels'))] for k in('WB','BD')}
D['census']=[S('WB',dl('Birbhum','people per km2, census'),'linepts',0,'Birbhum (Bolpur)'),S('NE',dl('South 24 Parganas','people per km2, census'),'linepts',0,'South 24 Parganas (delta)')]
dd=list(csv.DictReader(open('data/district-populations.csv')))
def dn(s): return [(x['year'],x['per_km2']) for x in dd if x['place'].startswith(s)]
D['distdens']=[S('WB',dn('Birbhum'),'linepts',0,'Birbhum (Bolpur)'),S('BD',dn('Chapai'),'linepts',0,'Chapai Nawabganj (Nachole)'),S('CT',dn('Kamphaeng'),'linepts',0,'Kamphaeng Phet'),S('JV',[(2010,1130047/701),(2020,1260506/701),(2025,1304428/701)],'linepts',0,'Klaten')]
cp=list(csv.DictReader(open('data/city-populations.csv')))
D['cities']=[]
for k,n in(('WB','Kolkata'),('BD','Dhaka'),('CT','Bangkok')):
    for st,kd in(('estimate','line'),('projection','proj')):
        D['cities'].append(S(k,[(x['year'],float(x['population_thousands'])/1000) for x in cp if x['place']==n and x['status']==st and '2025' in x['source']],kd,2,n))
# places income: current dollars -> constant 2021 dollars using the country's own ratio
kd,cd=({i:dict(v) for i,v in wb(c).items()} for c in('NY.GDP.PCAP.PP.KD','NY.GDP.PCAP.PP.CD'))
YS=range(1990,2025)
def pl(f,test,iso):
    for x in csv.DictReader(open(R+f)):
        if test(x): return [(y,float(x[str(y)])*kd[iso][y]/cd[iso][y]) for y in YS]
    raise SystemExit('missing '+f)
A1,A2='tabulated_adm1_gdp_perCapita.csv','tabulated_adm2_gdp_perCapita.csv'
rural=[('WB','Birbhum',A2,lambda x:x['GID_2']=='IND.36.4_1','IND'),('BD','Chapai Nawabganj',A2,lambda x:x['GID_2']=='BGD.5.5_1','BGD'),('CT','Kamphaeng Phet',A1,lambda x:x['Subnat'].startswith('Kam') and x['iso3']=='THA','THA'),('JV','Klaten',A2,lambda x:x['GID_2']=='IDN.10.14_1','IDN')]
city=[('WB','Kolkata',A2,lambda x:x['GID_2']=='IND.36.11_1','IND'),('BD','Dhaka',A2,lambda x:x['GID_2']=='BGD.3.1_1','BGD'),('CT','Bangkok',A1,lambda x:x['Subnat'].startswith('Bangkok'),'THA'),('JV','Jakarta',A1,lambda x:x['Subnat'].startswith('Jakarta'),'IDN')]
D['rural']=[S(k,pl(f,t,i),'line',0,n) for k,n,f,t,i in rural];D['city']=[S(k,pl(f,t,i),'line',0,n) for k,n,f,t,i in city]
# tests
jp={1961:63.06,1971:76.09,1980:91.27,1990:107.58,2000:121.35,2010:136.61,2020:151.59}
G=[]
for x in csv.DictReader(open('data/growth-by-period.csv')):
    a0,b0=x['period'].split('-')
    if int(a0)<1950: continue
    G.append([{'West Bengal':'WB','Bangladesh':'BD','Thailand':'CT'}[x['place']],x['period'],round(float(x['population_growth']),2),round(float(x['income_per_person_growth']),2)])
ys=sorted(jp)
for a0,b0 in((1961,1971),(1971,1990),(1990,2010),(2010,2020)): G.append(['JV',f'{a0}-{b0}',round(100*math.log(jp[b0]/jp[a0])/(b0-a0),2),round(100*math.log(inc['JV'][b0]/inc['JV'][a0])/(b0-a0),2)])
D['growth']=G
dens={k:{s['y0']+i:v for i,v in enumerate(s['v'])} for k,s in((s['k'],s) for s in D['density'])}
D['crowd']=[{'k':k,'t':[(y,dens[k][y],round(inc[k][y])) for y in range(1950,2026)]} for k in NAT]
def syn(f):
    r=[];on=0
    for l in open(f):
        t=l.split()
        if len(t)==4 and t[0].isdigit(): r.append((int(t[0]),float(t[2])))
    return r
W=[{'BD':.102,'JV':.587,'CT':.061,'NE':.251},{'BD':.120,'JV':.738,'CT':.126,'NE':.016}]
D['synth']=[S('WB',inc['WB'].items(),'line',0,'West Bengal, actual')]+[S('NE',[(y,sum(w*q[k][y] for k,w in W[j].items())) for y in range(1950,2026)],kd_,0,nm) for j,q,kd_,nm in((0,inc,'line','Mix, main income source'),(1,inc2,'proj','Mix, second income source'))]
SH=[('BD','BD',1970,'Bangladesh: cyclone, war, famine (1970)'),('WB','WB',1964,'West Bengal: drought and industrial slump (1964)'),('JV','JV',1997,'Java: Asian crisis (1997)'),('CT','CT',1996,'Central Thailand: Asian crisis (1996)'),('WB','WB',2019,'West Bengal: Covid (2019)'),('JV','JV',2019,'Java: Covid (2019)'),('CT','CT',2019,'Central Thailand: Covid (2019)')]
D['shocks']=[]
for c,k,y0,nm in SH:
    r=[]
    for src in(inc,inc2):
        v=src[k]; back=next(y for y in range(y0+2,2026) if v[y]>=v[y0]) if v[y0+1]>=v[y0] and v[y0+2]<v[y0] else next(y for y in range(y0+1,2026) if v[y]>=v[y0])
        r.append((back-y0,round(100*(min(v[y] for y in range(y0,back+1))/v[y0]-1),1)))
    v=inc[k]
    D['shocks'].append({'k':k,'name':nm,'y0':y0,'yrs':[r[0][0],r[1][0]],'drop':[r[0][1],r[1][1]],'v':[round(100*v[y]/v[y0],1) for y in range(y0,min(2026,y0+27))]})
    print(nm,r)
sw={'WB':[1965,1966,1971,1972,2020],'BD':[1971,1972,1974,1975,2020],'JV':[1998,1999,2020],'CT':[1997,1998,2020]}
D['noshock']=[]
for k in NAT:
    for a0,b0 in((1950,1990),(1990,2025)):
        g_={y:100*math.log(inc[k][y]/inc[k][y-1]) for y in range(a0+1,b0+1)}
        nn=[v for y,v in g_.items() if y not in sw[k]]
        D['noshock'].append([k,f'{a0}-{b0}',round(sum(g_.values())/len(g_),2),round(sum(nn)/len(nn),2)])
# hazard
D['sea']=[[x['region'],x['gauge'],int(x['first_year']),int(x['last_year']),float(x['mm_per_year']),float(x['plus_minus'] or 0)] for x in csv.DictReader(open('data/sea-level-rates.csv'))]
D['sea50']=[[x['region'],x['gauge']]+[round(float(x[c])/10,1) for c in('with_land_movement_mm_p17','with_land_movement_mm_p50','with_land_movement_mm_p83','sea_only_mm_p50')] for x in csv.DictReader(open('data/projection-2050.csv'))]
cum=ow('cumulative-co-emissions');pop=ow('population')
D['cum']=[[k,round(cum[i][-1][1]/dict(pop[i])[2023])] for k,i in NAT.items()]
# map
gj=json.load(open(R+'ne/c50.geojson'));M=[]
for f in gj['features']:
    P=f['properties'];n=P.get('ADMIN');ge=f['geometry'];cs=ge['coordinates'] if ge['type']=='MultiPolygon' else [ge['coordinates']]
    for poly in cs:
        r=poly[0];xs=[q[0] for q in r];yy=[q[1] for q in r]
        if max(xs)<80 or min(xs)>118 or max(yy)<-10 or min(yy)>29: continue
        if (max(xs)-min(xs))*(max(yy)-min(yy))<.15: continue
        o=[]
        for q in r:
            z=(round(min(122,max(76,q[0])),1),round(min(32,max(-13,q[1])),1))
            if not o or abs(z[0]-o[-1][0])+abs(z[1]-o[-1][1])>=.25:o.append(z)
        if len(o)>3:M.append([n,o])
D['map']=M
L=land['LKA'][-1][1]*100;gg,cc,uu=map(dict,(g['LKA'],cr['LKA'],u['LKA']));D['land']['SL']=[(y,round(100*cc[y]/L,1),round(100*gg.get(y,0)/L,1),round(100*uu.get(y,0)/L,1)) for y in sorted(cc) if y>=1900]
s=json.dumps(D,separators=(',',':'));open('build/data.json','w').write(s);print(len(s),{k:len(json.dumps(v)) for k,v in D.items() if len(json.dumps(v))>7000})
def at(n,ys):
    for s in [z for z in D[n] if z.get('p') or z.get('v')]:
        q=dict(s['p']) if 'p' in s else {s['y0']+i:v for i,v in enumerate(s['v'])}
        print(' ',n,s['k'],s.get('name',''),s['kind'],[(y,q[y]) for y in ys if y in q],'last',max(q),q[max(q)])
for n,ys in dict(rural=(1990,2010),city=(1990,2010),nshare=(1961,1990),nsur=(1961,1990),ch4=(1961,1990),irr=(1961,1990),N=(1990,),riceyield=(1961,1990),fossil=(1971,1990),tfr=(1950,1970,1990),density=(1950,1990),invest=(1970,1990),exports=(1970,1990),manuf=(1970,1990),farmjobs=(1991,),ans=(1990,),pm=(1990,),life=(1960,1990),u5=(1960,1990),vote=(1970,1991),literacy=(1961,1981),shared=()).items(): at(n,ys)
for k in('growth','noshock','cum'): print(k,D[k])
print({k:(v[0],v[-1]) for k,v in D['land'].items()})
for c in D['crowd']: print(c['k'],[t for t in c['t'] if t[0] in(1950,1970,1990,2010,2025)])
jc=[t for t in D['crowd'][2]['t'] if t[1]>=1925][0];print('Java at WB-2025 density',jc)
pp=ow('population');sg=ow('installed-solar-pv-capacity')
D['solarshare']=ows('share-electricity-solar',nd=2,y0=2005)
D['solarw']=[S(k,[(y,1e9*v/dict(pp[i])[min(y,2023)]) for y,v in sg[i] if y>=2005],'line',1,cname[k]) for k,i in NAT.items()]
D['bio']=json.load(open('build/biomass.json'));D['world']=json.load(open('build/world.json'))
# Sri Lanka tab: the same measures for Sri Lanka, with West Bengal where it has a figure and India where it does not
def wl(code): return [(int(x['date']),x['value']) for x in json.load(open(R+f'lka/wb-{code}.json'))[1] if x['countryiso3code']=='LKA' and x['value'] is not None]
def sl(p,nd=1,kind='line',name=None): return S('SL',p,kind,nd,name)
def rd(f): return list(csv.DictReader(open(f'data/{f}.csv')))
def of(n,**w): return [z for z in D[n] if all(z.get(a)==b for a,b in w.items())]
lp=dict(pop['LKA'])
q=dict(wl('NY.GDP.PCAP.PP.KD'));m_=dict(mad['LKA']);sli={y:(q[y] if y in q else q[1990]*m_[y]/m_[1990]) for y in range(1950,2026)}
D['slinc']=[S('WB',inc['WB'].items(),'line',0),sl(sli.items(),0)]
D['sllife']=of('life',k='WB')+[sl(wl('SP.DYN.LE00.IN'))];D['slu5']=of('u5',k='WB')+[sl(wl('SH.DYN.MORT'))]
D['sllit']=of('literacy',k='WB')+[sl([(1946,43.8),(1953,53.6),(1963,63.2),(1971,70.9),(1981,83.2)]+[a for a in wl('SE.ADT.LITR.FE.ZS') if a[0]>=2001],kind='linepts')]
g_=lambda v,a,b:round(100*math.log(v[b]/v[a])/(b-a),2)
wp={int(x['year']):float(x['value']) for x in dp if x['place']=='West Bengal' and x['measure']=='people per km2: population model'}
D['slgrow']=[[k,f'{a}-{b}',g_(P_,a,b),g_(I_,a,b)] for k,P_,I_ in(('WB',wp,inc['WB']),('SL',{**lp,**dict(wl('SP.POP.TOTL'))},sli)) for a,b in((1950,1970),(1970,1990),(1990,2018),(2018,2025))]
stf={int(a):float(b) for a,b in tf['LKA']}
D['sltfr']=[[z for z in D['tfrpath'] if z['k']=='WB'][0],{'k':'SL','t':[(y,round(sli[y]),round(stf[y],2)) for y in sorted(stf) if y in sli]}]
w_=dict(India=.412,Myanmar=.405,Nepal=.104,China=.079);ry=rd('rice-yields-16-countries')
D['slsyn']=[sl([(x['year'],float(x['Sri Lanka'])) for x in ry],2,name='Sri Lanka'),S('NE',[(x['year'],sum(float(x[k])*v for k,v in w_.items())) for x in ry],'proj',2,'Mix of countries with no ban')]
D['slfore']=[sl([(y,lp[y]/1e6) for y in range(1950,1971)],2,name='What happened'),S('NE',[(1951,7.5),(1960,10),(1970,14)],'proj',1,'Forecast printed in 1952')]
D['slvital']={'WB':[of('cbr',k='WB')[0],of('cdr',k='WB')[0]],'SL':[sl(wl('SP.DYN.CBRT.IN')),sl(wl('SP.DYN.CDRT.IN'))]}
def fl(f,el,item): return [(int(x['Year']),float(x['Value'])) for x in csv.DictReader(open(R+f'fao/lka/{f}')) if x['Element']==el and x['Item']==item and x['Value']!='' and x.get('Source','FAO TIER 1')=='FAO TIER 1' and int(x['Year'])<=2024]
cl=dict(fl('Inputs_LandUse.csv','Area','Cropland'));D['sldens']=of('density',k='WB')+[sl([(y,lp[y]/(v*10)) for y,v in cl.items() if y in lp],0)]
def two_(n,p,nd=1): return of(n,k='WB')+[sl(p,nd)]
D['slepath']=[z for z in D['epath'] if z['k']=='WB']+[{'k':'SL','name':'Sri Lanka','t':[(y,round(v),round(m_[y])) for y,v in foss['LKA'] if y in m_]}]
D['slmix']={'WB':mix['WB'],'SL':{c:enc(ow('per-capita-energy-stacked',c+'_per_capita_kwh')['LKA'],0) for c in('coal','oil','gas')}}
npk={}
for n,f in dict(N='nitrogen-fertilizer-application-per-hectare-of-cropland',P='phosphate-application-per-hectare-of-cropland',K='potash-fertilizer-application-per-hectare-of-cropland').items():
    npk[n]=dict(ow(f)['LKA']);D['sl'+n]=two_(n,npk[n].items())
D['slfert']=of('fert',k='WB')+[sl([(y,sum(npk[n][y] for n in 'NPK')) for y in sorted(npk['N'])],0)]
D['slnsur']=two_('nsur',fl(nb,'Cropland nitrogen per unit area','Nutrient balance'))
a_,b_=(dict(fl(nb,'Cropland nitrogen per unit area',i)) for i in('Mineral fertilizers','Input'));D['slnshare']=two_('nshare',[(y,100*a_[y]/b_[y]) for y in a_])
D['slirr']=two_('irr',fl('Inputs_LandUse.csv','Share in Cropland','Land area equipped for irrigation'))
ce=dict(fl('Emissions_crops.csv','Rice cultivation (Emissions CH4)','Rice'));wc=of('ch4',k='WB')[0];D['slch4']=[S('WB',[(wc['y0']+i,100*v/wc['v'][0]) for i,v in enumerate(wc['v'])],'line',0,'India'),sl([(y,100*v/ce[1961]) for y,v in ce.items()],0)]
for n,c in dict(invest='NE.GDI.TOTL.ZS',exports='NE.EXP.GNFS.ZS',manuf='NV.IND.MANF.ZS',farmjobs='SL.AGR.EMPL.ZS',ans='NY.ADJ.SVNG.GN.ZS',pm='EN.ATM.PM25.MC.M3').items(): D['sl'+n]=two_(n,wl(c))
D['slcum']=[z for z in D['cum'] if z[0]=='WB']+[['SL',round(cum['LKA'][-1][1]/lp[2023])]]
D['slsolw']=two_('solarw',[(y,1e9*v/lp[min(y,2023)]) for y,v in sg['LKA'] if y>=2005]);D['slsols']=two_('solarshare',[a for a in ow('share-electricity-solar')['LKA'] if a[0]>=2005],2)
D['slforest']=[z for z in D['forest'] if z['k']=='WB']+[sl(wl('AG.LND.FRST.ZS'))]
vd=ow('electoral-democracy-index','electdem_vdem__estimate_best');D['slvote']=[S(k,[a for a in vd[i] if a[0]>=1947],'line',2,n) for k,i,n in(('WB','IND','India'),('SL','LKA','Sri Lanka'))]
# the From Bolpur tab
_b=list(csv.DictReader(open('data/bolpur-local.csv')))
D['bpdens']=[S('WB',[(int(r['year']),round(float(r['value'])/2.589988)) for r in _b if 'square mile' in r['measure']],'linepts',0,'Bolpur area')]
D['bptown']=[S('WB',[(int(r['year']),float(r['value'])/1000) for r in _b if r['measure']=='people'],'linepts',1,'Bolpur town')]
_v=[r for r in csv.DictReader(open('data/birbhum-births-deaths-1901-1945.csv'))]
D['bpvital']=[S(k,[(int(r['year']),float(r[c])) for r in _v],'linepts',1,n) for k,c,n in(('NE','birth_rate','Births'),('WB','death_rate','Deaths'))]
print('years, and years with more deaths than births:',len(_v),[r['year'] for r in _v if float(r['deaths'])>float(r['births'])])
# why Sri Lanka was ahead in 1950: long series from Our World in Data
def old(f,a,b,step=1,nd=1,skip=()):
    R=[r for r in csv.reader(open(f))][1:];o=[]
    for k,c in(('WB','India'),('BD','Bangladesh'),('SL','Sri Lanka')):
        p=[(int(r[2]),float(r[3])) for r in R if r[0]==c and r[3] and a<=int(r[2])<=b and int(r[2])%step==0]
        if k not in skip and p: o.append(S(k,p,'line' if step==1 and nd==0 else 'linepts',nd,c))
    return o
D['slolife']=old(R+'owid/life-expectancy.csv',1900,1960);D['sloschool']=old('raw/marriage/schooling.csv',1870,1950,5,2);D['sloinc']=old('raw/marriage/income.csv',1870,1950,5,0,('BD',))
import glob as _g
crop=[r for r in csv.reader(open(_g.glob(R+'owid/cropland-per-person*.csv')[0]))][1:];D['slocrop']=[[k,c,round(float(r[3]),2)] for k,c in(('WB','India'),('BD','Bangladesh'),('SL','Sri Lanka')) for r in crop if r[0]==c and r[2]=='1950']
print({n:[(z['name'],(z.get('p') or [[z.get('y0'),z.get('v')]])[-1]) for z in D[n]] for n in('slolife','sloschool','sloinc')},D['slocrop'])
# rice
se=rd('sri-lanka-paddy-seasons');D['slseason']=[S('SL',[(x['harvest_year'],float(x['yield_kg_per_net_ha'])/1000) for x in se if x['season']==s],k,2,n) for s,k,n in(('Maha','linepts','Maha, main season'),('Yala','linepts2','Yala, second season'))]
im={int(x['year']):float(x['import_t']) for x in rd('sri-lanka-rice-imports')};D['slimp']=[sl([(y,v/1000) for y,v in im.items()],0,name='Rice imports')]
ry=ow('rice-yields');rp=dict(ow('rice-production')['LKA'])
D['slyield']=[S('WB',[(x['crop_year_end'],x['paddy_t_per_ha']) for x in rd('west-bengal-rice-yield') if int(x['crop_year_end'])<1980],'linepts',2),S('WB',[(x['crop_year_end'],x['paddy_t_per_ha']) for x in rd('west-bengal-rice-yield') if int(x['crop_year_end'])>1980],'linepts',2),sl(ry['LKA'],2)]
rv=rd('rice-varieties');pc=lambda pl,f:[(x['crop_year_start'],f(x)) for x in rv if x['place']==pl]
D['sladopt']=[S('SL',[(a,b) for a,b in pc('Sri Lanka',lambda x:x['new_varieties_pct']) if int(a)<1990],'line',1,'Sri Lanka, new short varieties'),S('SL',[(a,float(x['new_varieties_pct'])+float(x['older_improved_pct'])) for x in rv if x['place']=='Sri Lanka' and x['older_improved_pct'] for a in[x['crop_year_start']]],'proj',1,'Sri Lanka, all improved varieties'),S('WB',pc('West Bengal',lambda x:x['new_varieties_pct']),'linepts',1,'West Bengal, new varieties')]
D['slrice']=[S('WB',[(x['year'],x['value']) for x in dp if x['place']=='West Bengal' and x['measure']=='rice per person, kg a year' and int(x['year'])<2000],'line',0),S('WB',[(x['year'],x['value']) for x in dp if x['place']=='West Bengal' and x['measure']=='rice per person, kg a year' and int(x['year'])>2000],'line',0),sl([(y,1000*v*2/3/lp[min(y,2023)]) for y,v in rp.items()],0,name='Sri Lanka, grown at home'),S('SL',[(y,1000*(rp[y]*2/3+im[y])/lp[min(y,2023)]) for y in rp if y in im],'proj',0,'Sri Lanka, with imports')]
for n in('slinc','sllife','slu5','sllit','slfert','slN','slK','slepath','slnsur','slnshare','slirr','slans','slpm','slinvest','slexports','slmanuf','slfarmjobs','slsolw','slsols','slforest','slvote','sldens','slch4','slyield','slrice','slimp','slseason'):
    if n!='slepath': at(n,(1950,1960,1961,1965,1970,1975,1980,1985,1990,2000,2010,2015,2017,2018,2019,2020,2021,2022,2023,2024))
print(D['slgrow'],D['slcum'],D['land']['SL'][0],D['land']['SL'][-1],D['slepath'][1]['t'][0],D['slepath'][1]['t'][-1])
# marriage, sons and growth: tests made by marriage.py
mg=json.load(open('build/marriage.json'));bl=rd('births-deaths-long');mp=rd('marriage-panel');seen={}
for r in mp:
    if 1950<=int(r['year'])<=1970 and r['children_per_woman'] and r['code'] not in seen: seen[r['code']]=[r['code'],r['country'],int(r['year']),float(r['marriage_age']),float(r['children_per_woman'])]
UNB={}
for r in csv.DictReader(open('raw/marriage/un-births-deaths.csv')):
    v=list(r.values())
    if v[1] in('BGD','THA') and v[3] and v[4]: UNB.setdefault(v[1],[]).append((int(v[2]),round(float(v[3]),1),round(float(v[4]),1)))
def tr(c,n):
    q=UNB.get(c) or [(int(r['year']),float(r['births']),float(r['deaths'])) for r in bl if r['code']==c and int(r['year'])>=1800]
    return {'n':n,'s':[{'k':'WB','name':'Births','kind':'line','p':[[a,b] for a,b,_ in q]},{'k':'SL','name':'Deaths','kind':'line','p':[[a,d] for a,_,d in q]}]}
PO={}
for r in csv.DictReader(open('raw/marriage/population.csv')):
    v=list(r.values());PO.setdefault(v[1],{})[int(v[2])]=float(v[3])
D['mg']={'res':mg['res'],'bio':mg['bio'],'early':sorted(mg['early'],key=lambda r:r[7]-r[5]),'ev':mg['ev'],'sons':[[a,v] for a,cap,v in mg['sons'] if cap==8],'scat':list(seen.values()),
 'trans':[tr(*a) for a in(('SWE','Sweden'),('JPN','Japan'),('LKA','Sri Lanka'),('IND','India'),('BGD','Bangladesh'),('THA','Thailand'))],
 'pop':[{'k':k,'name':n,'kind':'line','p':[[y,round(PO[c][y]/PO[c][1870],3)] for y in range(1870,2021,10)]} for k,c,n in(('WB','IND','India'),('BD','BGD','Bangladesh'),('CT','THA','Thailand'),('SL','LKA','Sri Lanka'),('JV','IDN','Indonesia'))]}
# titles in The Economic Weekly and EPW: counts only, made by epw.py
ek=rd('epw-issue-counts');ec=list(ek[0]);ET=ec[4:-6];EP=ec[-6:-1]
EN=['Famine and food supply','Rice and farming','Fertilizer','Irrigation and water','Population and births','Health and deaths','Women and education','Income and poverty','Coal, oil and power','Forests and environment','Floods, storms and refugees','Elections and parties']
D['wk']={'topics':EN,'issues':[[int(r['year']),r['issue'],r['date'],int(r['titles']),[int(r[a]) for a in ET]]+([1] if r['date_note'] else []) for r in ek]}
ey=sorted({int(r['year']) for r in ek})
def ea(c,per,w=2):
    n={y:0 for y in ey};k=dict(n)
    for r in ek: n[int(r['year'])]+=int(r['titles']);k[int(r['year'])]+=int(r[c])
    return [[y,round(per*sum(k.get(z,0) for z in range(y-w,y+w+1))/sum(n.get(z,0) for z in range(y-w,y+w+1)),2)] for y in range(ey[0]+w,ey[-1]-w+1)]
D['wktopic']=[{'k':'WB','kind':'line','p':ea(a,100)} for a in ET]
D['wkplace']=[{'k':a,'kind':'line','p':ea(a,1000),'name':n} for a,n in zip(EP,('West Bengal','Bangladesh','Sri Lanka','Thailand','Indonesia'))]
ew=rd('epw-decade-words');D['wkwords']=[[f'{d}s' if d!='1950' else '1949 to 1959',[[r['word'],int(r['titles_with_word'])] for r in ew if r['decade']==d]] for d in sorted({r['decade'] for r in ew})]
D['wkreal']=[{'t':'Population and births','a':D['wktopic'][4],'n':'Births per 1,000 people','b':of('cbr',k='WB')[0],'y':[0,45]},{'t':'Fertilizer','a':D['wktopic'][2],'n':'Nitrogen, kg per hectare','b':D['slN'][0],'y':[0,130]},{'t':'Famine and food supply','a':D['wktopic'][0],'n':'Deaths per 1,000 people','b':of('cdr',k='WB')[0],'y':[0,25]}]
D['sun']=json.load(open('data/sri-lanka-sun-wind.json'))
json.dump(D,open('build/data2.json','w'),separators=(',',':'))
for s in D['solarw']+D['solarshare']: print(s['k'],s.get('v',s.get('p'))[-3:])
