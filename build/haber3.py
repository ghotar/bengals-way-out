"""North Korea against other Asian countries: writes the tables and study files for the weighted mix. Rule for the others: in Asia, a million people in 1965, full data 1975-2005."""
import sys;sys.path.insert(0,'build')
from haber import *
ys=range(1975,2006)
for k,d,dg in(('yield',Y,2),('deaths',D,2)):
    don=[c for c in use if region[c]=='Asia' and c!='PRK' and all(y in d[c] for y in ys)]
    f=f'data/haber-prk-{k}.csv'
    with open(f,'w',newline='') as h:
        w=csv.writer(h);w.writerow(['year','North Korea']+[name[c].replace(',','') for c in don])
        for y in ys: w.writerow([y]+[round(d[c][y]*(100 if k=='yield' else 100),dg) for c in ['PRK']+don])
    open(f'studies/haber/{"10" if k=="yield" else "11"}-north-korea-{k}.study','w').write(f"task = synthetic\ntitle = North Korea after it lost its nitrogen: {'cereal yield, hundredths of a tonne per hectare' if k=='yield' else 'deaths per 100,000 people a year (UN estimates)'}\ndata = {f}\ntime = year\ntarget = North Korea\ndonors = {', '.join(name[c].replace(',','') for c in don)}\nchange = 1994\n")
