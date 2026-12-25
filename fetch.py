"""Download the source files into raw/. Standard library only. About 90 MB."""
import concurrent.futures as cf, csv, io, os, urllib.request, urllib.parse, zipfile
os.makedirs('raw/owid', exist_ok=True); os.makedirs('raw/fao/lka', exist_ok=True); os.makedirs('raw/lka', exist_ok=True); os.makedirs('raw/ne', exist_ok=True)
def get(url, to, headers={}):
    if os.path.exists(to): return to + ' (kept)'
    q = urllib.request.Request(url, headers={'User-Agent': 'research-data-fetch/1.0', **headers})
    with urllib.request.urlopen(q, timeout=300) as r, open(to + '.part', 'wb') as f:
        while b := r.read(1 << 20): f.write(b)
    os.rename(to + '.part', to); return to
J = []
WB = 'https://api.worldbank.org/v2/country'
for i in 'NY.GDP.PCAP.PP.KD NY.GDP.PCAP.PP.CD SP.POP.TOTL SP.POP.0014.TO.ZS SP.DYN.CDRT.IN SP.DYN.CBRT.IN NE.EXP.GNFS.ZS NE.GDI.TOTL.ZS SL.AGR.EMPL.ZS NV.IND.MANF.ZS NY.ADJ.SVNG.GN.ZS EN.ATM.PM25.MC.M3'.split():
    J.append((f'{WB}/IND;BGD;THA;IDN/indicator/{i}?format=json&per_page=2000', f'raw/wb-{i}.json'))
for i in 'NY.GDP.PCAP.PP.KD SP.POP.TOTL SP.POP.0014.TO.ZS SP.DYN.CDRT.IN SP.DYN.CBRT.IN NE.EXP.GNFS.ZS NE.GDI.TOTL.ZS SL.AGR.EMPL.ZS NV.IND.MANF.ZS NY.ADJ.SVNG.GN.ZS EN.ATM.PM25.MC.M3 SP.DYN.LE00.IN SH.DYN.MORT SE.ADT.LITR.FE.ZS AG.LND.FRST.ZS'.split():
    J.append((f'{WB}/LKA/indicator/{i}?format=json&per_page=2000', f'raw/lka/wb-{i}.json'))
J.append((WB + '?format=json&per_page=400', 'raw/wb-country.json'))
OW = 'https://ourworldindata.org/grapher/{}.csv?csvType=full&useColumnShortNames=true'
for s in 'life-expectancy children-per-woman-un cumulative-co-emissions electoral-democracy-index fossil-fuels-per-capita gdp-per-capita-maddison-project-database installed-solar-pv-capacity land-area-km land-use-over-the-long-term nitrogen-fertilizer-application-per-hectare-of-cropland per-capita-energy-stacked phosphate-application-per-hectare-of-cropland population potash-fertilizer-application-per-hectare-of-cropland rice-production rice-yields share-electricity-solar'.split():
    J.append((OW.format(s), f'raw/owid/{s}.csv'))
J += [(OW.format('mean-body-mass-index-bmi-in-adult-males'), 'raw/obesity.csv'), (OW.format('mean-body-mass-index-bmi-in-adult-women'), 'raw/bmif.csv')]
for n in (1, 2): J.append((f'https://zenodo.org/api/records/18429133/files/tabulated_adm{n}_gdp_perCapita.csv/content', f'raw/tabulated_adm{n}_gdp_perCapita.csv'))
J.append(('https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson', 'raw/ne/c50.geojson'))
FAO = ['Environment_Cropland_nutrient_budget', 'Emissions_crops', 'Inputs_LandUse', 'Production_Crops_Livestock']
for n in FAO: J.append((urllib.parse.quote(f'https://bulks-faostat.fao.org/production/{n}_E_All_Data_(Normalized).zip', safe=':/()'), f'raw/fao/{n}.zip'))
os.makedirs('raw/marriage', exist_ok=True) # the Marriage and growth tab
J.append((WB + '/all/indicator/SP.DYN.SMAM.FE?format=json&per_page=20000', 'raw/marriage/marriage-age-worldbank.json'))
J.append(('https://raw.githubusercontent.com/open-numbers/ddf--gapminder--systema_globalis/master/countries-etc-datapoints/ddf--datapoints--age_at_1st_marriage_women--by--geo--time.csv', 'raw/marriage/marriage-age-gapminder.csv'))
for s, n in {'demographic-transition-sweden': 'mitchell-births-deaths', 'birth-rate-vs-death-rate': 'un-births-deaths', 'children-born-per-woman': 'fertility', 'child-mortality': 'child-deaths', 'population': 'population', 'gdp-per-capita-maddison-project-database': 'income', 'mean-years-of-schooling-long-run': 'schooling', 'sex-ratio-at-birth': 'sex-ratio'}.items(): J.append((OW.format(s), f'raw/marriage/{n}.csv'))
os.makedirs('raw/haber', exist_ok=True) # the Haber-Bosch tab
for s, f in {'world-population-with-and-without-fertilizer': 'haber/fed', 'share-cereals-animal-feed': 'haber/feed', 'daily-per-capita-caloric-supply': 'haber/cal', 'fertilizer-use-nutrient': 'owid/fertilizer-use-nutrient', 'cereal-yield': 'owid/cereal-yield'}.items(): J.append((OW.format(s), f'raw/{f}.csv'))
bad = 0
with cf.ThreadPoolExecutor(8) as ex:
    fs = {ex.submit(get, *j): j for j in J}
    for f in cf.as_completed(fs):
        try: print(f.result())
        except Exception as e: bad += 1; print('FAILED', fs[f][1], e)
if bad: raise SystemExit(f'{bad} files failed. Run this again to retry them.')
# keep the four countries from the FAO files, and Sri Lanka in files of its own
for n in FAO:
    z = zipfile.ZipFile(f'raw/fao/{n}.zip'); m = [i for i in z.namelist() if 'Normalized' in i][0]
    live = n.startswith('Production')
    with open('raw/fao/stocks.csv' if live else f'raw/fao/{n}.csv', 'w', newline='') as f, open(f'raw/fao/lka/{n}.csv', 'w', newline='') as g:
        w = csv.writer(f, quoting=csv.QUOTE_ALL if live else csv.QUOTE_MINIMAL); s = csv.writer(g)
        for i, x in enumerate(csv.reader(io.TextIOWrapper(z.open(m), encoding='latin-1'))):
            if i == 0:
                a, e = x.index('Area'), x.index('Element'); s.writerow(x)
                if not live: w.writerow(x)
            elif x[a] in ('India', 'Bangladesh', 'Thailand', 'Indonesia') and (not live or x[e] == 'Stocks'): w.writerow(x)
            elif x[a] == 'Sri Lanka' and (not live or x[e] == 'Stocks'): s.writerow(x)
print('done')
