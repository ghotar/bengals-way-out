# The five-year plan: what each year costs and how much of the electricity still comes from fuel. Run: python3 -I phases.py weather wind results.json
import json,sys,importlib.util as u
s=u.spec_from_file_location('model',__file__.replace('phases.py','model.py'));m=u.module_from_spec(s);s.loader.exec_module(m)
#        year, all solar GW, all wind GW, battery GWh, share of cars, stoves and boilers switched, demand TWh, prices (solar, wind, battery)
Y=[(1,4.6,.4,4,0,19.6,(810,1300,145)),(2,7.1,.8,9,.05,20.7,(780,1300,135)),(3,10.1,1.6,15,.20,21.7,(755,1300,125)),(4,14.1,2.8,22,.50,22.9,(735,1300,115)),(5,19.1,4.3,30,1,24.0,(720,1300,105))]
o=[];p=(m.HAVEPV,m.HAVEW,0)
for y,pv,w,b,e,d,c in Y:
    L=m.load(d,m.EV*m.G*e,m.IND*m.G*e,m.CK*m.G*e);r=m.run(L,pv,w,b,6.6);k=dict(solar=(pv-p[0])*c[0]/1000,wind=(w-p[1])*c[1]/1000,battery=(b-p[2])*c[2]/1000,grid=(pv-p[0]+w-p[1])*.4,backup=1.36/3 if y>2 else 0)
    o.append(dict(year=y,solar=pv,wind=w,battery=b,switched=e,need=round(sum(L)*.365,1),fuel_twh=round(r[1],1),fuel_share=round(1-r[0],3),spill=round(r[3],2),cost={a:round(v,2) for a,v in k.items()},spent=round(sum(k.values()),1)));p=(pv,w,b)
    print(o[-1])
print('total',round(sum(x['spent'] for x in o),1))
J=json.load(open(sys.argv[3]));J['phases']=o;json.dump(J,open(sys.argv[3],'w'),indent=1)
