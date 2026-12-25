# Weight of living mammals: people, livestock mammals, wild land mammals. Prints and saves build/biomass.json
import csv,json,collections
R='raw/';A={'India':'WB','Bangladesh':'BD','Indonesia':'JV','Thailand':'CT','Sri Lanka':'SL'};ISO={'WB':'IND','BD':'BGD','JV':'IDN','CT':'THA','SL':'LKA'}
def wb(c): return {(x['countryiso3code'],int(x['date'])):x['value'] for f in(R+f'wb-{c}.json',R+f'lka/wb-{c}.json') for x in json.load(open(f))[1] if x['value'] is not None}
pop,ch=wb('SP.POP.TOTL'),wb('SP.POP.0014.TO.ZS')
def bmi(f): return {(x[1],int(x[2])):float(x[3]) for x in list(csv.reader(open(R+f)))[1:]}
bm,bf=bmi('obesity.csv'),bmi('bmif.csv')
H={'WB':(1.65,1.53),'BD':(1.63,1.51),'JV':(1.63,1.52),'CT':(1.68,1.56),'SL':(1.64,1.53)} # adult height, m, held constant
st=collections.defaultdict(dict)
M={'Cattle':'cattle','Buffalo':'buffalo','Goats':'goats','Sheep':'sheep','Swine / pigs':'pigs'}
for x in [*csv.reader(open(R+'fao/stocks.csv')),*(x for x in csv.reader(open(R+'fao/lka/Production_Crops_Livestock.csv')) if 'Stocks' in x)]:
    if x[5] in M and x[11]!='' : st[A[x[2]],int(x[9])][M[x[5]]]=float(x[11])*(1000 if '1000' in x[10] else 1)
# average living weight per animal, all ages: low, middle, high (kg)
SA=dict(cattle=(130,180,240),buffalo=(230,290,350),goats=(12,16,24),sheep=(17,22,28),pigs=(28,45,60))
SE=dict(cattle=(200,260,320),buffalo=(280,350,420),goats=(15,20,28),sheep=(17,22,28),pigs=(35,55,75))
kg={'WB':SA,'BD':SA,'JV':SE,'CT':SE,'SL':SA}
W=(1.0,2.6,5.0) # wild land mammals, kg per hectare of land not cropped, grazed or built on
land=json.load(open('build/data.json'))['land'];LA={x['code']:0 for x in[]}
for x in csv.DictReader(open(R+'owid/land-area-km.csv')):
    if x['code'] in ISO.values(): LA[x['code']]=float(x['ag_lnd_totl_k2'])*100
def nat(k,y):
    t=land[k];a=[r for r in t if r[0]<=y][-1];b=[r for r in t if r[0]>=y][0]
    f=0 if a[0]==b[0] else (y-a[0])/(b[0]-a[0]);n=lambda r:100-r[1]-r[2]-r[3]
    return max(0,n(a)+f*(n(b)-n(a)))/100
def person(k,y):
    b=min(max(y,1975),2016);i=ISO[k];ad=(bm[i,b]*H[k][0]**2+bf[i,b]*H[k][1]**2)/2;c=ch[i,min(y,2024)]/100
    return [ad*.95*(1-c)+17*c, ad*(1-c)+20*c, ad*1.05*(1-c)+24*c]
def one(k,P,S,N,y):
    h=[P*w/1e9 for w in person(k,y)]                       # million tonnes
    l=[sum(S[s]*kg[k][s][j] for s in S)/1e9 for j in(0,1,2)]
    w=[N*W[j]/1e9 for j in(0,1,2)]
    sh=lambda a,b,c:100*a/(a+b+c)
    return dict(y=y,h=round(h[1],3),l=round(l[1],3),w=round(w[1],4),wr=[round(w[0],4),round(w[2],4)],s=round(sh(h[1],l[1],w[1]),1),lo=round(sh(h[0],l[2],w[2]),1),hi=round(sh(h[2],l[0],w[0]),1),ws=round(sh(w[1],h[1],l[1]),2),kgp=round(person(k,y)[1],1),by={s:round(S[s]*kg[k][s][1]/1e9,3) for s in S})
O={}
for k in ISO:
    O[k]=[one(k,pop[ISO[k],y],st[k,y],nat(k,y)*LA[ISO[k]],y) for y in range(1961,2025) if (k,y) in st]
    for y in(1961,1990,2024):
        r=[q for q in O[k] if q['y']==y][0];print(k,r,'kg/ha land:',round((r['h']+r['l']+r['w'])*1e9/LA[ISO[k]]))
# West Bengal itself, livestock census years with all five species (state people from the project's series)
wbS={2012:dict(cattle=16.51e6,buffalo=.597e6,goats=11.51e6,sheep=1.08e6,pigs=.65e6),2019:dict(cattle=19.08e6,buffalo=.631e6,goats=16.28e6,sheep=.95e6,pigs=.54e6)}
wbP={2012:91.5e6,2019:96.6e6}
O['WBstate']=[one('WB',wbP[y],wbS[y],.19*8.8752e6,y) for y in wbS]
for r in O['WBstate']:print('WB state',r)
json.dump(O,open('build/biomass.json','w'),separators=(',',':'))
