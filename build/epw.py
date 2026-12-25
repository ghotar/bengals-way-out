"""Count what the titles in each issue of The Economic Weekly and EPW are about.
Usage: epw.py <folder of contents pages> <private folder>. Writes counts only to data/; the titles stay in the private folder, because EPW's terms do not allow showing them in public."""
import re,glob,html,csv,sys,json,datetime,collections,os
src,priv=sys.argv[1],sys.argv[2]
TOPICS=[('food','Famine and food supply',r'famin|starvation|hunger|food ?grain|\bfood\b(?! for thought)|public distribution|ration shop|rationing|scarcity'),
('rice','Rice and farming',r'\brice\b|paddy|\bcrops?\b|agricultur|agrarian|\bfarm|harvest|green revolution|\bwheat\b|peasant|sharecrop|bargadar|tenancy|land reform|cultivat|high.yield'),
('fert','Fertilizer',r'fertili[sz]er|\burea\b|sindri|\bmanure'),
('water','Irrigation and water',r'irrigat|groundwater|\bwater|\bdams?\b|\bcanals?\b|river|tube.?well|\bDVC\b|damodar'),
('people','Population and births',r'population(?! of the working)|\bbirths?\b(?! of)|fertility(?! of (the )?soil)|family planning|contracept|sterili[sz]ation|demograph|\bcensus\b(?! of manuf)'),
('health','Health and deaths',r'\bhealth\b|mortality|\bdeaths?\b|malaria|nutrition|disease|epidemic|cholera|tuberculosis|\bcovid|pandemic|life expectancy|hospital|medical'),
('women','Women and education',r'\bwom[ae]n|gender|marriage|dowry|\bgirls?\b|literacy|\beducation|schools?\b'),
('income','Income and poverty',r'poverty|(?<!standard & )(?<!standard and )\bpoor\b|national income|per capita|inequalit|economic growth|living standard|standard of living|\bGDP\b|income distribution'),
('energy','Coal, oil and power',r'\bcoal|(?<!edible )(?<!castor )(?<!vegetable )(?<!mustard )(?<!groundnut )(?<!palm )\boil\b(?!.?seeds?)|petrol|\bpower (?:sector|supply|shortage|generation|crisis|projects?|plants?|tariff|failure|reform)|electric|\benergy|solar|nuclear power|natural gas'),
('env','Forests and environment',r'\bforest(?:s|ry)?\b|environment|ecolog|climate change|pollution|deforest|biodivers|wildlife|\bsoil'),
('shock','Floods, storms and refugees',r'(?<!operation )flood|cyclone|drought|earthquake|tsunami|refugee|partition|disaster'),
('vote','Elections and parties',r'election|elector|\bpolls?\b|\bvot(?:e|es|ing|ers?)\b|left front|\bCPI|trinamool|congress party')]
PLACES=[('WB','West Bengal',r'west bengal|calcutta|kolkata|birbhum|santiniketan|singur|nandigram|naxalbari|sundarban|damodar'),
('BD','Bangladesh',r'bangla ?desh|east pakistan|east bengal|dacca|dhaka'),('SL','Sri Lanka',r'sri ?lanka|ceylon|colombo(?! plan)|jaffna|\bLTTE'),
('CT','Thailand',r'thailand|\bthai\b|bangkok|\bsiam\b'),('JV','Indonesia',r'indonesia|\bjava\b|jakarta|djakarta|sukarno|suharto')]
CT=[(k,re.compile(r,re.I)) for k,_,r in TOPICS];CP=[(k,re.compile(r,re.I)) for k,_,r in PLACES]
# titles that are only company accounts or statistics tables say little about a topic
SKIP=re.compile(r'compan|statistics|advert|appointment|announcement|cover-?page|years-ago|editors-desk|market|stock-exchange|index',re.I)
NOT=re.compile(r'^(cover ?page|inside page|calcutta diary|last lines|programmes?|advertisements?|contents|letters?( to (the )?editor)?|from (50|25) years ago.*|.*years ago.*|appointments.*)$',re.I) # regular columns and notices, not titles
M={m:i+1 for i,m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split())}
iss=[];T=[];EMPTY=[];W=collections.defaultdict(collections.Counter)
for f in glob.glob(src+'/*.html'):
    y,n=re.search(r'journal_(\d{4})_([\d-]+)\.html',f).groups();t=open(f,errors='replace').read()
    t0=t;m=re.search(r'page-title">([^<\n]*)',t);h=html.unescape(m[1]).split('Issue No',1)[-1].partition(',')[2] if m else ''
    q=re.search(r'(\d{1,2})(?:[\s–&-]+\d{1,2})*\s+([A-Z][a-z]{2})',h);yy=re.search(r'(19|20)\d\d',h)
    d=datetime.date(int(yy[0]),M[q[2].lower()],int(q[1])).isoformat() if q and yy and q[2].lower() in M else ''
    t=t0;seen={}
    for u,x in re.findall(r'<a[^>]+href="(/journal/%s/%s/[^"]+\.html)"[^>]*>(.*?)</a>'%(y,n),t,re.S):
        x=html.unescape(re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',x))).strip()
        if x and u not in seen: seen[u]=x
    if not seen: EMPTY.append((y,n,d)); continue # a page with no contents, usually a second entry for an issue already listed
    c=collections.Counter();k=0;p=collections.Counter()
    for u,x in seen.items():
        s=u.split('/')[4];no=SKIP.search(s) or NOT.match(x);tags=[] if no else [a for a,r in CT if r.search(x)];pl=[] if no else [a for a,r in CP if r.search(x)]
        T.append((y,n,d,s,x,'https://www.epw.in'+u,' '.join(tags+pl)))
        if no: continue
        k+=1;c.update(tags);p.update(pl)
        W[int(y)].update(set(re.findall(r"[a-z]{4,}",x.lower())))
    iss.append([int(y),n,d,k]+[c[a] for a,_ in CT]+[p[a] for a,_ in CP])
iss.sort(key=lambda r:(r[0],int(r[1].split('-')[0])));T.sort(key=lambda r:(r[0],int(r[1].split('-')[0])))
# a few pages carry a wrong or missing date. Keep the longest run of dates that goes forward in each year; place the others between their neighbours, and say so
fixed=[];O=datetime.date.fromisoformat
for y in sorted({r[0] for r in iss}):
    q=[r for r in iss if r[0]==y];best=[]
    for i,r in enumerate(q):
        ok=bool(r[2]) and r[2][:4]==str(y);prev=[best[k] for k in range(i) if best[k] and q[best[k][-1]][2]<r[2]] if ok else []
        best.append((max(prev,key=len) if prev else [])+[i] if ok else [])
    good=max(best,key=len)
    for i,r in enumerate(q):
        if i in good: r.append('');continue
        a=max((g for g in good if g<i),default=None);b=min((g for g in good if g>i),default=None);o=r[2]
        lo=O(q[a][2]) if a is not None else O(q[b][2])-datetime.timedelta(7*(b+1));a=-1 if a is None else a
        hi=O(q[b][2]) if b is not None else lo+datetime.timedelta(7*(len(q)-a));b=len(q) if b is None else b
        r[2]=min(lo+(hi-lo)*(i-a)/(b-a),datetime.date(y,12,31)).isoformat();r.append('estimated');fixed.append((y,r[1],o,r[2]))
print('dates estimated:',len(fixed),fixed)
H=['year','issue','date','titles']+[a for a,_ in CT]+[a for a,_ in CP]+['date_note']
csv.writer(open('data/epw-issue-counts.csv','w',newline=''),lineterminator='\n').writerows([H]+iss)
os.makedirs(priv,exist_ok=True)
csv.writer(open(priv+'/titles.csv','w',newline=''),lineterminator='\n').writerows([['year','issue','date','section','title','link','tags']]+T)
json.dump({y:W[y] for y in sorted(W)},open(priv+'/words.json','w'))
print('pages with no contents:',EMPTY)
print(len(iss),'issues',len(T),'titles',sum(r[3] for r in iss),'counted;',sum(1 for r in iss if not r[2]),'issues with no date')
tot=collections.Counter()
for r in iss:
    for a,b in zip(H[3:-1],r[3:-1]): tot[a]+=b
print(dict(tot))
# words that mark each decade: log ratio of use against all other decades, with a floor on the count
import math
STOP=set('''page uses shri five beyond impact accent seventh fourth eighth fifth multidimensional from with that this what into over after about more than have been does their them they will when where which while upon under between among against some other others only again also towards toward through without within before during still your ours were here there these those then very much many most such own part parts letter letters editor notes note review reviews book books comment reply rejoinder further post script commentary correspondent january february march april june july august september october november december issue weekly economic political volume number special article articles discussion current statistics round table introduction perspective perspectives editorial india indian indias report reports study studies some case question questions view look looking towards back first second third 1950s clippings chair chairman coverpage around diary affairs directors amid navigating insights remembering west north south east southern last evidence dharma salaam delhi uttar pradesh bombay karnataka mysore maharashtra gujarat tamil nadu bihar kerala problem problems challenges spaces technique hindustan mahindra tata corporation desh peking london steady assurance limited company companies half year years annual market markets corrigendum corrigenda erratum obituary index contents announcement announcements advertisement appointments'''.split())
dec=collections.defaultdict(collections.Counter);nt=collections.Counter()
for r in T:
    if SKIP.search(r[3]) or NOT.match(r[4]): continue
    d=int(r[0])//10*10;d=1950 if d==1940 else d;nt[d]+=1
    dec[d].update({w for w in re.findall(r"[a-z]{4,}",re.sub(r"[’']s\b",'',r[4].lower().replace('bangla desh','bangladesh'))) if w not in STOP})
allw=sum(dec.values(),collections.Counter());N=sum(nt.values());o=[]
for d in sorted(dec):
    sc=[]
    for w,c in dec[d].items():
        if c<max(12,nt[d]*.0012): continue
        a=c/nt[d];b=(allw[w]-c+1)/(N-nt[d]+1);sc.append((math.log(a/b)*math.sqrt(c),w,c))
    for s,w,c in sorted(sc,reverse=True)[:18]: o.append([d,w,c,nt[d]])
csv.writer(open('data/epw-decade-words.csv','w',newline=''),lineterminator='\n').writerows([['decade','word','titles_with_word','titles_in_decade']]+o)
