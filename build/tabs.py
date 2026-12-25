# The Methods, Code guide and References tabs. page.py adds them. Lists of data series are read from the code, so they can't fall behind it.
import re,html
E=html.escape
def P(*x): return '<div class="prose">'+''.join(f'<p>{a}</p>' for a in x)+'</div>'
def H(i,t,*b): return f'<section id="{i}"><h2>{t}</h2>'+''.join(b)+'</section>'
def UL(*x): return '<div class="prose"><ul>'+''.join(f'<li>{a}</li>' for a in x)+'</ul></div>'
def sub(t): return f'<h3 class="sub">{t}</h3>'
def T(cap,head,rows):
    return f'<div class="tw" tabindex="0"><table class="big"><caption>{cap}</caption><thead><tr>'+''.join(f'<th scope="col">{a}</th>' for a in head)+'</tr></thead><tbody>'+''.join('<tr>'+f'<th scope="row">{r[0]}</th>'+''.join(f'<td>{a}</td>' for a in r[1:])+'</tr>' for r in rows)+'</tbody></table></div>'
def code(t): return f'<pre tabindex="0"><code>{E(t.strip(chr(10)))}</code></pre>'
def eq(t,w): return f'<div class="eq"><p>{t}</p><p class="note">{w}</p></div>'
def top(items): return '<nav aria-label="On this tab"><ul>'+''.join(f'<li><a href="#{a}">{b}</a></li>' for a,b in items)+'</ul></nav>'
A=lambda u,t:f'<a href="{u}">{t}</a>'
DOI=lambda d,t:A('https://doi.org/'+d,t)

METHODS='<div class="head"><h1>How the comparison works, and how far to trust it</h1><p class="lede">For economists, geologists and political scientists. This is a comparison of four regions chosen by judgment. It can rule some explanations out. It cannot prove a cause.</p></div>'+top([('m-design','Design'),('m-income','Income'),('m-tests','Tests'),('m-econ','For economists'),('m-geo','For geologists'),('m-pol','For political scientists'),('m-tool','Causal toolkit'),('m-lanka','Sri Lanka tab'),('m-haber','Haber-Bosch tab'),('m-next','What would settle it')])+''.join([
H('m-design','The question and the design',
P('In the model of Malthus, output per person rises, people have more surviving children, and the larger population eats up the gain. A strict trap therefore makes three predictions. Income stays flat. Births and deaths respond to income. More crowded places are poorer, other things equal.',
'We compare West Bengal and Bangladesh with Java and Central Thailand, all rice regions in monsoon Asia. Each region is one case. Yearly figures within a region are not separate evidence, because one year depends heavily on the last. So the real sample is four, however many years the charts show.'),
T('What each prediction met in the data',['Prediction','What we looked at','Result'],[
['Income stays flat','Income per person, 1950 to 1990','Held in both Bengals, roughly. Ended about 1990'],
['Hunger and disease hold the population down','Child deaths and life expectancy','Failed after 1950. Both improved while income stood still'],
['Births fall only once people are richer','Births per woman against income','Failed in Bengal. Births fell by about a third first'],
['Crowded places are poorer','Java, then 105 countries','Failed. Java is more crowded per km² of farmland and richer'],
]),
P('The two tests in the story were written down before the page was built. Much of the data was already known by then, so they are checks and not blind tests.')),
H('m-income','How regional income was built',
P('No office publishes a long income series for these regions, so ours is an estimate.'),
eq('<i>regional income</i> = <i>national income per person</i> × <i>region’s income relative to the nation</i>','National income is in 2021 international dollars. The ratio comes from published regional accounts, and straight lines join the years when it was published.'),
UL('<b>West Bengal has one ratio about every ten years:</b> 97% of India’s income in 1980, 82% in 1990 and 98% in 2000. The turning point could lie anywhere from about 1986 to 1992.',
'<b>Straight lines hide short swings.</b> Do not date a recession, or run a yearly regression, on the West Bengal series.',
'<b>A second series</b> uses the Maddison Project, rescaled to the same 2025 level. For Bangladesh the two differ by up to a third in the 1970s.',
'<b>Borders matter.</b> Central Thailand leaves out Bangkok, while West Bengal includes Kolkata and Java includes Jakarta. This works against Thailand in the comparison.',
'<b>District incomes</b> are modelled by Kummu and others from coarser records. The file is in current dollars. We converted it with each country’s own World Bank price ratio, so its levels do not match the regional chart.')),
H('m-tests','The calculations, one by one',
sub('Crowding across 105 countries'),
eq('<i>g</i><sub>i</sub> = α + β ln(<i>people per km² of cropland, 1950</i>)<sub>i</sub> + γ ln(<i>income, 1950</i>)<sub>i</sub> + <i>region</i><sub>i</sub> + ε<sub>i</sub>','g is average yearly growth of income per person from 1950 to 2022, in log points. Region is the World Bank region. Ordinary least squares, one row per country, no population weights.'),
P('The sample is every country with more than 1 million people in 1950 and data at both ends. The result is <b>+0.16 percentage points a year for each doubling of crowding</b>, with a 95% range from −0.01 to 0.33. The standard errors are HC3, which allow for unequal variance. The errors do not allow for neighbouring countries moving together. The estimate describes an association. It says little about what would happen if one country became more crowded.'),
sub('A weighted mix in place of West Bengal'),
P('This is the synthetic control method. It chooses weights of at least zero that sum to one, so that a mix of the other regions follows West Bengal as closely as possible (least squares) before 1967. The mix is 59% Java, 25% Northeast Thailand, 10% Bangladesh and 6% Central Thailand. By 1990 West Bengal is about $2,960 below it.',
'With four donor regions there is no meaningful significance test. The date 1967 marks no single policy, and Bangladesh had its own disasters soon after. So read the gap as a description.'),
sub('Recovery from shocks'),
P('Recovery time is the number of years until income is back at its level just before the shock. We report both income series. West Bengal’s figures rest on state data about ten years apart, so its recovery times are rough. The “no shock” averages drop named years and average the rest. That removes the fall but keeps the rebound, which flatters the result.'),
sub('What if births or deaths had not changed?'),
P('These paths come from this project’s own population model. They change one rate and hold everything else constant, including migration and income, so they are arithmetic and not forecasts.'),
sub('People as a share of living mammals'),
eq('<i>share</i> = <i>people</i> ÷ (<i>people</i> + <i>livestock mammals</i> + <i>wild land mammals</i>), by weight','People: population times average body weight. Livestock: animal counts times a fixed weight per species. Wild: 2.6 kg per hectare of land outside farms and towns.'),
P('Livestock weights are our assumptions, and the wild figure is scaled down from a world total. The low and high cases move all of them together, which gives about ten points either way.')),
H('m-econ','For economists: where to push',
T('Main threats to the argument',['Threat','Why it matters here','What we did'],[
['Four chosen cases','The twins were picked by hand. Another set could give another answer','Said so, and added the 105-country check'],
['Measured income','Regional ratios are sparse and prices differ within countries','Showed a second series. Did not adjust for regional prices'],
['Everything changed at once','Births, exports, investment and fuel use moved together after 1990','Made no claim about which one caused growth'],
['Income may drive births','The link can run both ways','Compared timing only. In Bengal births moved first'],
['Survivors in the data','Countries lacking 1950 data drop out of the 105','Not corrected'],
['Regions trade and people move','Neighbours are not independent, and Kolkata drew migrants','Not corrected'],
]),
P('For the theory, start with '+DOI('10.1257/aer.90.4.806','Galor and Weil (2000)')+' on leaving the trap, '+DOI('10.1257/aer.101.5.2003','Ashraf and Galor (2011)')+' on testing it before 1500, and Boserup (1965) for the opposite view, that crowding pushes farmers to raise yields. Adjusted net savings is the World Bank’s measure. It leaves out groundwater, soil and wildlife, so a positive value is weak evidence of sustainability.')),
H('m-geo','For geologists: what “twin” means here',
P('The regions share monsoon rain and rice, not one geological history. <b>The match was made by judgment. This page has no soil, elevation or rainfall table to back it.</b> A formal match on those would be the most useful addition.'),
T('The settings differ in ways that matter',['Place','Setting','Consequence'],[
['Bolpur','Western edge of the Bengal plain, in lateritic Rarh country ('+DOI('10.1007/978-3-319-90427-6_2','Ghosh and Guchhait 2018')+')','Do not treat it as active delta'],
['Nachole','The raised Barind Tract, with Pleistocene clay ('+DOI('10.1007/s12594-013-0089-4','Aftabuzzaman and others 2013')+')','Depends on deep wells for the dry season'],
['Kamphaeng Phet','Upper part of the Chao Phraya basin','A settlement frontier until the 1970s, so its land history is short'],
['Klaten','Below Merapi volcano, on Java','Volcanic soils. The least alike of the rural places'],
]),
UL('<b>Water tables:</b> the depths are press reports of agency data. They are not a well network, and one modelling study finds a rise in parts of the Barind. '+DOI('10.1016/j.scitotenv.2026.182345','Roy (2026)')+' is a recent assessment. Check it before citing any depth here.',
'<b>Sea level:</b> tide gauges record the sea and the land together. The rates cover different years, so compare them with care. Bangkok’s gauge mainly shows land sinking from groundwater pumping. For the Bengal delta see '+DOI('10.1073/pnas.1912921117','Becker and others (2020)')+'.',
'<b>Forest:</b> older and newer maps use different methods. The jump between them is not new forest.',
'<b>Farmland before 1960:</b> HYDE is a model that spreads national totals over a map. The jump in Bangladesh after 1950 is partly a change of source.',
'<b>Nitrogen and methane:</b> both are FAO calculations from activity data, not field measurements.')),
H('m-pol','For political scientists: what the vote index can carry',
eq('<i>index</i> = (100 − <i>largest party’s share of the vote</i>) × (<i>share of the population that voted</i>) ÷ 100','Vanhanen’s index of democracy, as we apply it. A higher number means a more contested vote with more people taking part.'),
UL('<b>It is simple and reproducible,</b> but it does not see fraud, violence or a boycott. West Bengal’s 1972 vote was widely called rigged and still scores.',
'<b>West Bengal’s line is ours,</b> worked out from state results. The national lines come from the published data. A state inside a federation is not the same kind of unit as a country.',
'<b>Turnout is a share of everyone,</b> not of adults. A younger population scores lower for that reason alone.',
'<b>Timing is all we show.</b> Land reform, Partition, the 1971 war, martial law and the 1991 opening are not coded as variables, and no institutional explanation was tested.',
'<b>The colonial records count what officials wrote down.</b> Registers missed many births and deaths. For 1921–30 they give 27.6 births per 1,000 people, against a later estimate near 42.'),
P('The idea that strong family ties held back growth mainly in a closed, capital-short economy was formed after seeing the data. This data cannot test it.')),
H('m-tool','The causal toolkit behind the tests',
P('The weighted mix was run with a separate toolkit written in Rattle, a language in which code can carry proofs. Its core methods come from <b>Miguel Hernán and James Robins, '+A('https://miguelhernan.org/whatifbook','<i>Causal Inference: What If</i>')+'</b>. They ask you to describe the trial you would run if you could, and then to say what must be true for your data to stand in for it.'),
T('Their conditions, applied to this page',['Condition','Meaning','Does it hold here?'],[
['Exchangeability','The places would have fared alike without the difference under study','Not shown. They differ in history, policy and soil'],
['Positivity','Every kind of place could have had either condition','No. There are only four regions'],
['Consistency','The “treatment” is one well-defined thing','No. “Population pressure” is not a single action'],
]),
P('So the page does not claim a causal effect. The toolkit’s statistics are tested, not proved: 84 built-in checks, 20 of them against numbers printed in the book, and 88 of 93 marks on public problems with known answers. What is proved are two rules for spending decisions. The Code guide tab explains them. <b>No proof about code can show that crowding did, or did not, cause poverty in Bengal.</b>')),
H('m-marriage','How the Marriage and growth tab was made',
P('The hypothesis came from the project’s director: early marriage and son preference lead to rapid growth if no shock intervenes. We split it into steps and tested each one.'),
UL('<b>Data.</b> Marriage ages from Gapminder and the World Bank, joined to births and deaths from Mitchell to 1949 and the United Nations from 1950. The joined table has one row for each country and year with a marriage age.',
'<b>Before 1950:</b> births, deaths and natural growth on marriage age, with fixed effects for each quarter century. <b>Since 1950:</b> children per woman on marriage age, with fixed effects for decades, then the logs of child deaths and income and years of schooling, then fixed effects for countries. Errors are clustered by country.',
'<b>Schooling is a hard case.</b> It may cause late marriage, and early marriage may cut it short. Holding it fixed can hide part of the true effect. Holding child deaths fixed alone also removes the link.',
'<b>Other checks.</b> Leaving out one continent at a time leaves the result since 1950 near zero. The largest estimate, without Europe, is 0.06 fewer children for each year of delay. A change in marriage age also did not predict births in the next ten years.',
'<b>Not tested by us:</b> son preference. Those figures come from a study of 64 countries. The chart of planned family sizes is a calculation.')),
H('m-weekly','How The Weekly tab was made',
P('We read the contents page of every issue that the magazine lists on its own site: 3,574 issues with contents, and 86,149 entries. We left out company accounts, statistics, market reports, letters pages, notices and reprints of old items. That leaves 70,493 titles.'),
UL('<b>Subjects.</b> A title belongs to a subject if it contains one of a fixed list of words. The lists are in <code>build/epw.py</code>. One title can belong to several subjects.',
'<b>Decade words.</b> For each word we compare its rate in one decade with its rate in all the others. The score is the log of that ratio times the square root of the number of titles.',
'<b>Private and public.</b> The magazine’s terms do not allow its content to be shown in public. The page and the public files hold counts, dates and links only.')),
H('m-bolpur','How the From Bolpur tab was made',
P('It goes from a town to a region to the ground, because each answers a different question. Bolpur has few figures of its own: the density of its police station area from 1872 to 1951, and the town’s population from 1941. The rest is for Birbhum district.',
'The density series was read from the 1951 census. Its columns were checked against the district row, which shows the same dip in 1921. Rates of birth and death use registered counts over the population of that year, estimated between censuses. The drawing of the ground is a sketch, not a survey.')),
H('m-lanka','How the Sri Lanka tab was made',
P('Sri Lanka was added later, at the request of the project’s director, and the result was known before the choice. So it is an illustration and not a fifth test case.'),
UL('<b>The ban is a sharp event, not a clean experiment.</b> Fuel, pesticides and foreign money ran short in the same season. There is no untouched part of the country to compare with. That is why the tab shows several estimates, from 24% to 53%, and no estimate of its own.',
'<b>Yields use different rulers.</b> Sri Lanka counts paddy per net hectare, without field banks. In 2019–20 to 2021–22 that made yields about 12% higher than per gross hectare. West Bengal counts milled rice, which we multiply by 1.5.',
'<b>The share of growth from yields</b> is ln(yield ratio) ÷ ln(production ratio) between the first and last year. It describes the growth and does not explain it.',
'<b>Income before 1990</b> is the World Bank’s 1990 level moved back with the Maddison Project’s growth rates.',
'<b>The shares of improved rice</b> before 1983 come from agriculture departments through two surveys of the period. Definitions differ: Sri Lanka counts its own medium-height varieties as new.',
'<b>The sun and wind plan</b> balances supply and demand for every hour of 2022 to 2024, then searches for the cheapest mix that meets 95% of demand. Sunshine is the average of five places. Wind is a weighted average of four, with speeds adjusted so that yearly output matches the power company’s plan. Reservoirs may move water within a month but not between seasons.',
'<b>Prices in the plan</b> are averages over five years, in 2025 dollars: panels $750 per kW, wind $1,300 per kW, batteries $120 per kWh, grid work $400 per kW and extra backup plants $600 per kW. The world averages in 2025 were $667 for panels, $976 for wind and $140 for batteries. The grid and backup prices are guesses.',
'<b>Switching to electricity</b> is assumed to need 30% of the energy in the fuel for transport, 80% for factory heat and 62% for cooking. Fuel use grows by 2% a year.')),
H('m-haber','How the Haber-Bosch tab was made',
P('The question came from the project’s director: is the Haber-Bosch process essential to population growth, and is it the main cause? The first is accounting. The second is about cause. The tests were written down before they were run, though the world totals and North Korea’s fertilizer use had been seen.'),
UL('<b>Main test.</b> 140 countries with a million people or more in 1965, in eleven five-year periods from 1966 to 2020. The outcome is births less deaths per 1,000 people. The cause is the log of one plus kilograms of nitrogen per hectare of cropland in the five years before. The model has fixed effects for countries and periods, and errors clustered by country.',
'<b>With other things held equal:</b> child deaths, income and schooling before the period. Nitrogen may itself change these, so the result is shown with and without them.',
'<b>A check that the method can find an effect:</b> the same model finds higher cereal yields.',
'<b>Added after seeing the result:</b> the five checks on parts of the data. “Without the richest” leaves out 40 countries with $4,900 a head or more around 1968.',
'<b>What it can miss.</b> Food is traded, so nitrogen used in one country can feed another. Country tests cannot rule out an effect on the world as a whole.',
'<b>North Korea and Cuba</b> are two cases and not a test. A weighted mix of 28 Asian countries was tried for North Korea’s yields. Seven of the 28 had gaps at least as large.')),
H('m-next','What would settle it',
UL('A yearly income series for West Bengal, rebuilt from state accounts on one basis.',
'Twins chosen by a formula, from soil, rainfall, slope and access to the sea, with the list fixed before looking at income.',
'Many districts instead of four regions, with 1951 crowding set against later growth, and allowance for neighbours moving together.',
'Groundwater levels from monitoring wells in both Barind and Birbhum.',
'Regional energy, fertilizer and livestock figures, so that countries no longer stand in for regions.'))])

CODE='<div class="head"><h1>Code guide</h1><p class="lede">For software engineers. The page is one static HTML file, built with standard Python and plain JavaScript. The causal toolkit is a separate Rattle program.</p></div>'+top([('c-run','Build it'),('c-map','File map'),('c-data','Data format'),('c-chart','Add a chart'),('c-check','Checks'),('c-traps','Traps'),('c-tool','Rattle toolkit'),('c-proof','Proofs'),('c-jstor','JSTOR title finder'),('c-own','Credits')])+''.join([
H('c-run','Build it',
P('You need Python 3.8 or later and no packages. Run these from the top folder. The order matters, because the mammal weights read one file that <code>data.py</code> writes, and <code>data.py</code> reads the result.'),
code('''python3 fetch.py            # downloads about 90 MB into raw/
python3 build/world.py      # 105-country check  -> build/world.json
python3 build/data.py       # chart data         -> build/data.json
python3 build/biomass.py    # mammal weights     -> build/biomass.json
python3 build/data.py       # again, to include  -> build/data2.json
python3 build/page.py       # writes index.html'''),
P('<code>fetch.py</code> gets most files from the original publishers. A fresh download on 24 December 2026 rebuilt the same chart data, byte for byte. Publishers revise their data, so a later one may differ.')),
H('c-map','File map',
T('What each file does',['File','Job'],'@FILES@'),
P('Everything ships in one HTML file: styles, chart data as JSON, and scripts. There is no framework and no server. The one outside request is for the font, and the page still works without it.')),
H('c-data','Data format',
P('<code>data2.json</code> maps a chart’s name to its data. Most entries are lists of series. A series with a value for every year stores only its first year, to keep the page small.'),
code('''every year from y0:   {"k": "WB", "kind": "line", "y0": 1950, "v": [1360, 1361, 1370, ...]}
scattered years:      {"k": "WB", "kind": "linepts", "p": [[1901, 200], [1911, 207], ...]}
a label of its own:   {"k": "CT", "kind": "thin", "name": "Thailand, whole country", ...}'''),
UL('<code>k</code> picks the colour and the default name: <code>WB</code> West Bengal, <code>BD</code> Bangladesh, <code>JV</code> Java, <code>CT</code> Central Thailand, <code>NE</code> Northeast Thailand, <code>SL</code> Sri Lanka.',
'<code>kind</code> picks the mark. <code>line</code> and <code>thin</code> are solid, <code>pts</code> and <code>linepts</code> have dots, and <code>proj</code> and <code>proj2</code> are dashed projections.',
'In JavaScript, <code>pts(s)</code> turns either form into <code>[year, value]</code> pairs.')),
H('c-chart','Add a chart',
P('It takes four edits. This example adds a series from Our World in Data. Replace <code>my-series</code> with the name in the chart’s web address.'),
code('''# 1. fetch.py: add my-series to the list of Our World in Data names

# 2. build/data.py: make the series
D['mine'] = ows('my-series')            # reads raw/owid/my-series.csv

// 3. build/figs.js: say how to draw it, with the lowest and highest value
L('mine', {s: D.mine, y: [0, 12], tf: F.n1});

# 4. build/page.py: place it, with a title, a unit, a note and a legend
fig('mine', 'What the chart shows', 'Unit, years', 'Source: name it here.', C4)'''),
P('<code>L</code> draws a line chart and also makes its tooltip and its table. For another form, set <code>FIG.name = {d: draw, t: table}</code>. <code>d</code> gets the empty box to draw in, and <code>t</code> returns the rows of the table, with the header first. Charts are drawn again when the window changes width.')),
H('c-check','Checks',
P('<code>build/shot.js</code> opens the page in headless Chrome at phone and desktop widths, in light and dark. It needs Google Chrome for Mac and a recent Node.'),
code('''mkdir -p /tmp/shots
node build/shot.js /tmp/shots 1280l     # wide, light. Also 390l, 700d and 1280d'''),
UL('No text may overlap or be cut off, and no drawing may leave its chart.','Every figure needs a drawing and a table, with no <code>NaN</code> or <code>undefined</code>.','The slider and tabs must work, and every chart but the map needs a tooltip.','<code>page.py</code> stops if two elements share an id.'),
P('These checks cover the drawing. They do not check that a number is right.')),
H('c-traps','Traps in the data',
UL('<b>Current dollars.</b> The district income files are in current prices, unlike everything else. <code>data.py</code> converts them.',
'<b>Two sources in one file.</b> The FAO emissions file holds two sets of figures. Keep only the rows marked <code>FAO TIER 1</code>.',
'<b>A break in 2019.</b> FAO’s irrigated area for Bangladesh jumps from 5.56 to 7.78 million hectares. The code splits the line there.',
'<b>Hand-copied weights.</b> The mix for the synthetic control is typed into <code>data.py</code> from <code>results/</code>. If you rerun the study, update it.',
'<b>Old regions.</b> British Bengal’s borders changed in 1905, 1912 and 1947. Do not join series across those years without reading the notes.')),
H('c-tool','The Rattle toolkit',
P('Rattle is close to Rust, with contracts added. The toolkit builds on Apple Silicon Macs with <code>rattle-mac</code>.'),
code('''./build.sh                               # builds the tools, runs 84 checks
bin/causal examples/made-up-choice.study # runs one study
./prove.sh                               # proves the two spending rules
./prove-refusals.sh                      # breaks them, and expects a refusal'''),
P('You describe a study in a text file. This is the one behind the weighted mix:'),
code('@STUDY@'),
T('How it is put together',['Part','What it holds','Proved?'],[
['<code>analysis/</code>','The statistics: effects, diagrams, survival, synthetic control and more','No, tested'],
['<code>budget/</code>','Two rules for spending money','Yes'],
['<code>app/</code>','The command line tool. One function for each <code>task</code>','No, tested'],
['<code>tests/</code>','84 checks against known answers, and simulated studies','Not applicable'],
]),
P('The program has a manual page. It lists all 21 tasks and their settings, the file formats, and what an error means. We checked its list of settings against the program itself.'),
'<details class="man"><summary>Read the manual page</summary>'+code('@CAUSALMAN@')+'</details>',
P('To add a method, write it in <code>analysis/src/</code>, add a task function in <code>app/src/main.rs</code>, and add a check in <code>tests/src/main.rs</code> with an answer you know from elsewhere. The program refuses a setting it does not know, so list the allowed names first.')),
H('c-proof','What is proved',
P('A test tries some inputs. A proof covers every input that the contract allows. Here is one rule, with its promises:'),
code('''#[total]
pub fn take(spent: u64, cost: u64, budget: u64) -> u64
    requires { spent ≤ budget }
    ensures within { result ≤ budget }
    ensures exact { (result ≡ spent) ⊎ (result ≡ spent + cost) }
{
    if cost <= budget - spent {
        return spent + cost;
    }
    spent
}'''),
UL('<code>requires</code> is what the caller must supply, and <code>ensures</code> is what the function then guarantees.',
'<code>#[total]</code> means that it always finishes and never crashes, so the sum cannot overflow.',
'The second rule, <code>may_fund</code>, never approves an option unless its evidence is marked causal and its chance of paying off is high enough.'),
P('To show that the proof has teeth, <code>prove-refusals.sh</code> breaks the rules in three ways. The prover refused all three and gave an example that fails.',
'<b>What is not proved:</b> the statistics, the program that calls the rules, whether a label such as “causal” is honest, and the last step to Apple machine code.')),
H('c-jstor','The JSTOR title finder',
P('This small Rust program helped us find papers. JSTOR offers a file that lists what its library holds. The file has 12.7 million records and is 13.9 GB unzipped, too big for most tools to open. The program reads it in about 20 seconds on a Mac mini and picks out the titles that bear on our questions.',
'One thread unzips the file and cuts it into blocks. The others check the titles. Only a few blocks are in memory at once.'),
T('Checked on the file of 24 December 2026',['Check','Result'],[('Records read','12,728,403, none unreadable'),('Items from the two weeklies','69,409, from 1966 to 2018'),('Items from other sources','9,227'),('Separate check in Python','the same 69,409 items, titles and dates'),('Your own keywords, checked in Python','every match agrees'),('Built-in tests','12 of 12 passed'),('Repeat run','identical files')]),
P('It can also search for your own keywords, given on the command line or in a file. It has a manual page:'),
code('@JSTORMAN@'),
P('It matches words in titles, so it finds papers to read. It does not say what they show. No number on this page comes from it. JSTOR’s file and the lists made from it are private and are not shared here. '+A('https://github.com/ghotar/bengals-way-out/tree/main/tools/jstor-titles','The program’s own code is public')+'.')),
H('c-own','Credits and license',
P('Written by Claude, directed by Taranga. The code is public under the MIT license: '+A('https://github.com/ghotar/bengals-way-out','data and page code')+' and '+A('https://github.com/ghotar/causal-action-toolkit','Rattle toolkit')+'. Every Rattle file opens with a credit to Miguel Hernán and James Robins and says what it takes from their book. They have not reviewed or endorsed the code.'))])

def ref(who,yr,title,where,link,use): return f'<li>{who} ({yr}). {title}{"" if title.endswith((".","?")) else "."} {where} {link}<span class="use">{use}</span></li>'
def refs(*r): return '<ol class="refs">'+''.join(r)+'</ol>'
D_=lambda d:A('https://doi.org/'+d,'doi:'+d)
U_=lambda u:A(u,'doi:'+u[16:] if u.startswith('https://doi.org/') else re.sub(r'^https?://(www\.)?','',u).split('/')[0])
def simple(t,u,use): return f'<li>{t} {U_(u) if u else ""}<span class="use">{use}</span></li>'
REFS='<div class="head"><h1>References</h1><p class="lede">Grouped by how much weight they can bear. The line under each entry says what it was used for here.</p></div>'+top([('r-core','Methods'),('r-papers','Research papers'),('r-data','Data sets'),('r-official','Official records'),('r-colonial','Colonial records'),('r-weak','Press and encyclopedias'),('r-read','Further reading')])+''.join([
H('r-core','Methods',
P('The first entry matters most. Miguel Hernán and James Robins’s book shaped how the causal toolkit asks questions and how it answers them.'),
refs(ref('Hernán MA, Robins JM','2020','<b><i>Causal Inference: What If</i></b>','Boca Raton: Chapman &amp; Hall/CRC.',U_('https://miguelhernan.org/whatifbook'),'The basis of the toolkit. We used the draft of 2 January 2024'),
ref('Abadie A, Diamond A, Hainmueller J','2010','Synthetic control methods for comparative case studies: estimating the effect of California’s tobacco control program','<i>Journal of the American Statistical Association</i> 105(490), 493–505.',D_('10.1198/jasa.2009.ap08746'),'The weighted mix for West Bengal'),
ref('MacKinnon JG, White H','1985','Some heteroskedasticity-consistent covariance matrix estimators with improved finite sample properties','<i>Journal of Econometrics</i> 29(3), 305–325.',D_('10.1016/0304-4076(85)90158-7'),'The errors in the 105-country check'),
ref('Callaway B, Sant’Anna PHC','2021','Difference-in-differences with multiple time periods','<i>Journal of Econometrics</i> 225(2), 200–230.',D_('10.1016/j.jeconom.2020.12.001'),'In the toolkit, not used on this page'),
ref('VanderWeele TJ, Ding P','2017','Sensitivity analysis in observational research: introducing the E-value','<i>Annals of Internal Medicine</i> 167(4), 268–274.',D_('10.7326/M16-2607'),'In the toolkit, not used on this page'),
ref('Conley TG','1999','GMM estimation with cross sectional dependence','<i>Journal of Econometrics</i> 92(1), 1–45.',D_('10.1016/S0304-4076(98)00084-0'),'In the toolkit, not used on this page'))),
H('r-papers','Research papers',refs(
ref('Alamgir M','1980','<i>Famine in South Asia: Political Economy of Mass Starvation</i>','Cambridge, MA: Oelgeschlager, Gunn &amp; Hain.','','The high figure for deaths in 1974'),
ref('Arunin S, Pongwichian P','2015','Work on salt-affected soils in Thailand','',D_('10.11457/swsj.69.319'),'Salt-affected land'),
ref('Becker M, Papa F, Karpytchev M, and others','2020','Water level changes, subsidence, and sea level rise in the Ganges–Brahmaputra–Meghna delta','<i>PNAS</i> 117(4), 1867–1876.',D_('10.1073/pnas.1912921117'),'Sea level in the Bengal delta'),
ref('Bolt J, van Zanden JL','2024','Maddison-style estimates of the evolution of the world economy: a new 2023 update','<i>Journal of Economic Surveys</i> 39(2), 631–671.',D_('10.1111/joes.12618'),'National income since 1950'),
ref('Dalrymple DG','1986','<i>Development and Spread of High-Yielding Rice Varieties in Developing Countries</i>','Washington, DC: US Agency for International Development.',U_('http://books.irri.org/9711041596_content.pdf'),'New rice varieties in Sri Lanka, and what became of IR8 there'),
ref('Drechsel P, Madhuwanthi P, Nisansala D, and others','2025','On the feasibility of an agricultural revolution: Sri Lanka’s ban of chemical fertilizers in 2021','<i>Food Security</i>.',D_('10.1007/s12571-025-01528-6'),'Whether organic fertilizer could replace the ban’s losses. Read through the authors’ institute, IWMI'),
ref('Erisman JW, Sutton MA, Galloway J, and others','2008','How a century of ammonia synthesis changed the world','<i>Nature Geoscience</i> 1, 636–639.',D_('10.1038/ngeo325'),'How many people nitrogen fertilizer feeds'),
ref('Field E, Ambrus A','2008','Early marriage, age of menarche, and female schooling attainment in Bangladesh','<i>Journal of Political Economy</i> 116(5), 881–930.',D_('10.1086/593333'),'A cleaner test of what early marriage causes'),
ref('Filmer D, Friedman J, Schady N','2009','Development, modernization, and childbearing: the role of family sex composition','<i>World Bank Economic Review</i> 23(3), 371–398.',U_('https://documents1.worldbank.org/curated/en/468001468180900405/pdf/776290JRN020090mily0Sex0Composition.pdf'),'Son preference and further births in 64 countries'),
ref('Garusinghe and others','2025','Impact of the fertilizer import ban in 2021 on paddy yield and farm economics in Polonnaruwa District, Sri Lanka','<i>Journal of Dry Zone Agriculture</i> 11(2), 31–39.',D_('10.4038/jdza.v11i2.139'),'The fall in one district'),
ref('Ghose D, Fraga E, Fernandes A','2023','Fertilizer import bans, agricultural exports, and welfare: evidence from Sri Lanka','Early draft.',U_('https://www.aeaweb.org/conference/2024/program/paper/9ESZ74dF'),'The dates of the ban. Its 8% estimate is replaced by the later version'),
ref('Ghose D, Fraga E, Fernandes A','2023','Trade policy and access to intermediate inputs: quantifying the welfare costs of a fertilizer shortage','World Bank Policy Research Working Paper 10642, later version.',U_('https://documents1.worldbank.org/curated/en/099557412122318720/pdf/IDU104598f2e1bdd714d911a7781a48abca1ac80.pdf'),'Yields after allowing for weather, and a model of losing all imported fertilizer'),
ref('Greenspoon L, Krieger E, Sender R, and others','2023','The global biomass of wild mammals','<i>PNAS</i> 120(10).',D_('10.1073/pnas.2204892120'),'The weight of wild mammals'),
ref('Hansen MC, Potapov PV, Moore R, and others','2013','High-resolution global maps of 21st-century forest cover change','<i>Science</i> 342, 850–853.',D_('10.1126/science.1244693'),'Tree cover since 2000, collected but not charted'),
ref('Haque U, Hashizume M, Kolivras KN, and others','2012','Reduced death rates from cyclones in Bangladesh: what more needs to be done?','<i>Bulletin of the World Health Organization</i> 90(2), 150–156.',D_('10.2471/BLT.11.088302'),'Cyclone deaths'),
ref('Henry L','1961','Some data on natural fertility','<i>Eugenics Quarterly</i> 8(2), 81–91.',D_('10.1080/19485565.1961.9987465'),'Births by age where nobody limits them'),
ref('Herdt RW, Capule C','1983','<i>Adoption, Spread, and Production Impact of Modern Rice Varieties in Asia</i>','Los Baños: International Rice Research Institute.',U_('https://iaes.cgiar.org/sites/default/files/pdf/85.pdf'),'New rice varieties in Sri Lanka and West Bengal, 1964 to 1981'),
ref('Jaroenongard C, Babel MS, Shrestha S, and others','2021','Projecting relative sea level rise under climate change at the Phrachula Chomklao Fort tide gauge in the Upper Gulf of Thailand','<i>Water</i> 13(12), 1702.',D_('10.3390/w13121702'),'Sea level at Bangkok’s river mouth'),
ref('Kashyap R, Villavicencio F','2016','The dynamics of son preference, technology diffusion, and fertility decline underlying distorted sex ratios at birth','<i>Demography</i> 53(5), 1261–1281.',D_('10.1007/s13524-016-0500-z'),'How choosing boys lowered births in South Korea'),
ref('Klein Goldewijk K, Beusen A, Doelman J, Stehfest E','2017','Anthropogenic land use estimates for the Holocene – HYDE 3.2','<i>Earth System Science Data</i> 9, 927–953.',D_('10.5194/essd-9-927-2017'),'How the land-use model works. The page uses the version on Our World in Data'),
ref('Kongshaug G','1998','Energy consumption and greenhouse gas emissions in fertilizer production','IFA Technical Conference, Marrakech.','','Nitrogen’s share of the energy in fertilizer'),
ref('Kummu M, Kosonen M, Masoumzadeh Sayyar S','2025','Downscaled gridded global dataset for gross domestic product (GDP) per capita PPP over 1990–2022','<i>Scientific Data</i> 12.',D_('10.1038/s41597-025-04487-x'),'Income by district and province'),
ref('Mitchell BR','2013','<i>International Historical Statistics</i>','Palgrave Macmillan. Read through Our World in Data.',U_('https://ourworldindata.org/grapher/demographic-transition-sweden'),'Births and deaths before 1950'),
ref('NCD Risk Factor Collaboration','2016','Trends in adult body-mass index in 200 countries from 1975 to 2014','<i>The Lancet</i> 387, 1377–1396.',D_('10.1016/S0140-6736(16)30054-X'),'Body weight. The page uses the version on Our World in Data'),
ref('Scherbov S, Pothisiri W, Prasitsiriphon O, and others','2026','Survival and life expectancy inequality by gender in Thai provinces: trends from 2015 to 2023','<i>PLOS One</i> 21(5), e0348587.',D_('10.1371/journal.pone.0348587'),'Life expectancy in Kamphaeng Phet and Bangkok'),
ref('van der Eng P','2024','Mortality from the 1944–1945 famine in Java, Indonesia','<i>Asia-Pacific Economic History Review</i> 64(2), 192–212.',D_('10.1111/aehr.12287'),'Famine deaths in Java'),
ref('Vanhanen T','2000','A new dataset for measuring democracy, 1810–1998','<i>Journal of Peace Research</i> 37(2), 251–265.',D_('10.1177/0022343300037002008'),'The vote index'))),
H('r-data','Data sets',refs(
simple('Kummu M and others. District and province income, version of 1990–2024. Zenodo record 18429133. CC BY 4.0.','https://doi.org/10.5281/zenodo.18429133','Income in the small places and cities'),
simple('Maddison Project Database 2023. CC BY 4.0.','https://doi.org/10.34894/INZBF2','National income'),
simple('FAOSTAT, UN Food and Agriculture Organization.','https://www.fao.org/faostat/','Nutrient budgets, rice methane, irrigated land and livestock'),
simple('UN World Urbanization Prospects, 2018 and 2025 editions.','https://population.un.org/wup/','City populations'),
simple('UN World Population Prospects.','https://population.un.org/wpp/','Births per woman and population paths'),
simple('Permanent Service for Mean Sea Level, tide gauge trends.','https://psmsl.org','Sea level at eight gauges'),
simple('IPCC Sixth Assessment Report, sea-level projections at tide gauges.','https://www.ipcc.ch/report/ar6/wg1/','Sea level in 2050'),
simple('NASA POWER, hourly sunshine and wind.','https://power.larc.nasa.gov/','Sun and wind in Sri Lanka, 2022 to 2024'),
simple('IRENA. Renewable Power Generation Costs in 2025, summary.','https://www.irena.org/-/media/Files/IRENA/Agency/Publication/2026/Jul/IRENA_TEC_RPGC_2025_Executive_summary_2026.pdf','Costs of panels, wind, mirrors and batteries'),
simple('Natural Earth, country outlines. Public domain.','https://www.naturalearthdata.com','The map')),
sub('World Bank series'),'<ul class="codes">@WB@</ul>',sub('Our World in Data series'),P('Our World in Data republishes work by others, including the Energy Institute, the Global Carbon Project, HYDE, IRENA, Ember and the UN. Each page names its source.'),'<ul class="codes">@OW@</ul>'),
H('r-official','Official records and surveys',refs(
simple('National Family Health Survey, India, rounds 1 to 6, with district fact sheets.','https://dhsprogram.com','Child deaths, health and schooling in West Bengal'),
simple('Demographic and Health Surveys, Bangladesh.','https://dhsprogram.com','Child deaths and health in Bangladesh'),
simple('Sample Registration System, Registrar General of India.','https://censusindia.gov.in','Life expectancy and deaths'),
simple('Forest Survey of India, state forest reports.','https://fsi.nic.in','Forest in West Bengal'),
simple('Ceylon Electricity Board. Long Term Generation Expansion Plan 2025–2044.','https://www.ceb.lk/front_img/img_reports/1748839124LTGEP-2025-2044-FINAL_c.pdf','Demand to 2031, and the yield of wind by region'),
simple('Sri Lanka Sustainable Energy Authority. Energy Balance 2023.','https://energy.gov.lk/images/energy-balance/energy-balance-2023.pdf','Fuel used by transport, factories and homes'),
simple('Department of Census and Statistics, Sri Lanka. Paddy statistics by season, metric units.','https://www.statistics.gov.lk/Agriculture/StaticalInformation/PaddyStatistics','Rice harvests before, during and after the ban'),
simple('World Bank, 1976. Eastern Region Foodgrain Production Review: West Bengal.','','Rice yields and land in West Bengal, 1964 to 1975, and fertilizer'),
simple('Visva-Bharati, Agro-Economic Research Centre, study 176, on hybrid rice in West Bengal.','https://www.visvabharati.ac.in/file/Summary-176.pdf','West Bengal’s rice yield in 1984–85 and its new varieties in 1995 and 2009'),
simple('Statistical Handbook of West Bengal, 2000, repeated in a World Bank paper on land reform.','https://documents1.worldbank.org/curated/en/794571468752714952/pdf/308250IN0West01rty01see0also0307591.pdf','Share of rice land in each season'),
simple('Royal Forest Department, Thailand.','','Forest in Thailand'),
simple('Statistics Indonesia (BPS), long form of the 2020 census.','https://www.bps.go.id','Child deaths and life expectancy in Java'),
simple('West Bengal Human Development Report, 2004.','','Life expectancy in Birbhum and Kolkata, 2001'),
simple('West Bengal Irrigation Department, Mayurakshi project.','https://wbiwd.gov.in/index.php/applications/mayurakshi','Size of the canal scheme'))),
H('r-colonial','Colonial records',P('Internet Archive scans and spreadsheets of printed government books. Machine-read digits contain errors, so check a number against the scan before you cite it.'),refs(
simple('Statistical Abstracts of British India, 1840 to 1920, as spreadsheets by the Digital South Asia Library.','https://dsal.uchicago.edu/statistics/','Most of the Colonial records tab'),
simple('Census of India 1931, volume V, Bengal. '+A('https://archive.org/details/in.ernet.dli.2015.56022','Part I')+' and '+A('https://archive.org/details/in.ernet.dli.2015.56024','Part II')+'.','','District populations, 1901 to 1931'),
simple('Census of India 1951, volume VI, West Bengal, '+A('https://archive.org/details/dli.bengal.10689.18054','Part IA')+'.','','Birbhum in 1901'),
simple('West Bengal '+A('https://archive.org/details/in.ernet.dli.2015.23239','Statistical Abstract 1947')+'.','','Five districts on 1941 borders'),
simple('Bengal Public Health Reports, 1925 to 1946, starting with '+A('https://archive.org/details/b31406403','1925')+'.','','Births, deaths and infant deaths'),
simple('District statistics books for Birbhum, 24 Parganas, Khulna, Malda and Dacca, 1901 to 1921, such as '+A('https://archive.org/details/dli.ministry.07470','Birbhum 1901–02')+'.','','District births, deaths and prices'))),
H('r-weak','Press and encyclopedias',P('<b>Trace these to an official source before you cite them.</b> We could not.'),refs(
simple('Dialogue Earth, on the water emergency in northwest Bangladesh.','https://dialogue.earth/en/water/bangladesh-to-declare-water-emergency-in-northwest/','Barind water tables'),
simple('The Daily Star, on Dhaka’s water table.','https://www.thedailystar.net/environment/natural-resources/water-resources/news/dhaka-stares-down-the-barrel-water-3487861','Dhaka’s water table'),
simple('Daily FT, on the 2022 tea crop, from the Sri Lanka Tea Board.','https://www.ft.lk/front-page/2022-tea-crop-plunges-to-lowest-in-26-years/44-744472','Tea after the fertilizer ban'),
simple('The Morning, on a survey of 11 districts by the Hector Kobbekaduwa Agrarian Research and Training Institute.','https://www.themorning.lk/articles/TGzobRvE7j7YaKtqb4aF','The highest estimate of the fall in rice yields'),
simple('Al Jazeera, on payments to Sri Lanka’s farmers.','https://www.aljazeera.com/news/2022/1/26/sri-lanka-200-million-compensation-farmers-organic-crops-drive','The cost of compensation'),
simple('Census results for women’s literacy in Sri Lanka, 1946 to 1981, repeated in papers of its National Science Foundation library.','','Women who could read before 1981'),
simple('BSS, 2018, on deep wells in the Barind.','https://wp.bssnews.net/?p=65264','Number of deep wells'),
simple('The Business Standard, on solar irrigation.','https://www.tbsnews.net/agriculture/why-cost-effective-solar-irrigation-not-gaining-pace-837596','Solar pumps in Bangladesh'),
simple('Outlook, on solar power in West Bengal.','https://www.outlookindia.com/national/in-west-bengal-bjp-govt-pushes-solar-projects-as-it-reverses-tmc-approach','Solar power in West Bengal'),
simple('The Financial Express and The Daily Star, on the 2024 soil salinity survey.','','Salt-affected land in Bangladesh'),
simple('Tempo, on Java’s forest area.','https://en.tempo.co/amp/1447060/environment-ministry-forest-area-in-java-island-only-at-24-percent','Forest in Java'),
simple('Wikipedia, '+A('https://en.wikipedia.org/wiki/Chao_Phraya_Dam','Chao Phraya Dam')+' and '+A('https://en.wikipedia.org/wiki/Jatiluhur_Dam','Jatiluhur Dam')+'.','','Sizes of two irrigation schemes'),
simple('Wikipedia, '+A('https://www.citypopulation.de','citypopulation.de')+' and '+A('https://statoids.com','statoids.com')+', repeating census counts.','','District populations'))),
H('r-read','Further reading',P('These are for context. No number on the page comes from them.'),refs(
ref('Malthus TR','1798','<i>An Essay on the Principle of Population</i>','London: J. Johnson.','','The original argument'),
ref('Boserup E','1965','<i>The Conditions of Agricultural Growth</i>','London: Allen &amp; Unwin.','','The opposite view: crowding pushes yields up'),
ref('Galor O, Weil DN','2000','Population, technology, and growth: from Malthusian stagnation to the demographic transition and beyond','<i>American Economic Review</i> 90(4), 806–828.',D_('10.1257/aer.90.4.806'),'A model of leaving the trap'),
ref('Ashraf Q, Galor O','2011','Dynamics and stagnation in the Malthusian epoch','<i>American Economic Review</i> 101(5), 2003–2041.',D_('10.1257/aer.101.5.2003'),'A test on the world before 1500'),
ref('Morgan JP, McIntire WG','1959','Quaternary geology of the Bengal Basin, East Pakistan and India','<i>Geological Society of America Bulletin</i> 70, 319.',D_('10.1130/0016-7606(1959)70[319:QGOTBB]2.0.CO;2'),'Geology of the Bengal Basin'),
ref('Ghosh S, Guchhait SK','2018','Modes of formation, palaeogene to early Quaternary palaeogenesis and geochronology of laterites in Rajmahal Basalt Traps and Rarh Bengal of Lower Ganga Basin','In <i>Quaternary Geomorphology in India</i>, 25–60. Springer.',D_('10.1007/978-3-319-90427-6_2'),'The laterites around Bolpur'),
ref('Aftabuzzaman M, Kabir S, Islam MK, Alam MS','2013','Clay mineralogy of the Pleistocene soil horizon in Barind Tract, Bangladesh','<i>Journal of the Geological Society of India</i> 81, 677–684.',D_('10.1007/s12594-013-0089-4'),'The clay around Nachole'),
ref('Roy','2026','Integrated assessment of groundwater depletion, climatic drought and land surface dynamics in the semi-arid Barind Tract, Bangladesh','<i>Science of the Total Environment</i> 1053, 182345.',D_('10.1016/j.scitotenv.2026.182345'),'Water in the Barind')),
sub('Bolpur and the ground beneath it'),refs(
simple('Usha Mukherjee, Sriniketan experiment in rural reconstruction. <i>The Economic Weekly</i>, 25 October 1952.','https://research.gold.ac.uk/id/eprint/20910/22/sriniketan_experiment_in_rural_reconstruction.pdf','Read. The institute’s work and its claim about malaria'),
simple('Banglapedia, Barind Tract.','https://en.banglapedia.org/index.php/Barind_Tract','The raised clay terraces around Nachole'),
ref('Waikhamnuan T, Chawchai S, Bissen R, Choowong M','2024','Preliminary geotourism study of laterite attraction in Kamphaeng Phet Province, northern Thailand','<i>Bulletin of Earth Sciences of Thailand</i> 16(1), 29–47.',U_('https://ph01.tci-thaijo.org/index.php/bestjournal/article/view/254721'),'Summary only. Sandy terraces with laterite west of the town'),
simple('A review of groundwater arsenic in the Bengal Basin. <i>Current Pollution Reports</i>, 2015.','https://link.springer.com/doi/10.1007/s40726-015-0022-0','Abstract only. Arsenic on old and young ground'),
simple('Birbhum district website, agriculture.','https://birbhum.gov.in/?p=29577','Share of farmland irrigated. The page gives no year'),
simple('Wikipedia, Bolpur.','https://en.wikipedia.org/wiki/Bolpur','Town population, 1941 to 2011')),
sub('Why Sri Lanka was ahead in 1950'),refs(
ref('Langford CM','1996','Reasons for the decline in mortality in Sri Lanka immediately after the Second World War','<i>Health Transition Review</i> 6(1).',U_('https://openresearch-repository.anu.edu.au/bitstream/1885/41304/2/Langf2_1.pdf'),'Read. Health centers, school meals and the share of DDT'),
ref('Sanderatne N','1994','Political commitment and economic sustainability: early achievements and later strains in Sri Lanka’s social development','<i>Sri Lanka Journal of Social Sciences</i> 17(1–2).',U_('https://dl.nsf.gov.lk/bitstreams/7423cf4a-2d9f-4648-b295-e68e8ed9ec14/download'),'Read in part. The vote and the tea estates; women who could read, 1953'),
ref('Gray RH','1974','The decline of mortality in Ceylon and the demographic effects of malaria control','<i>Population Studies</i> 28(2).',U_('https://www.jstor.org/stable/2173955'),'Abstract only. About 23% of the fall in deaths was due to malaria control'),
ref('Chaudhary L','2008','Taxation and educational development: evidence from British India','Conference paper, June 2008.',U_('https://text.www2.warwick.ac.uk/fac/soc/economics/seminars/seminars/conferences/econchange/programme/chaudhary_-_venice.pdf'),'Read in part. Low public spending in British India, and what more spending did'),
simple('Wikipedia, State Council of Ceylon, and Bengal famine of 1943.','https://en.wikipedia.org/wiki/State_Council_of_Ceylon','The vote in 1931; deaths in the famine')),
sub('Haber-Bosch and population'),refs(
ref('Erisman JW, Sutton MA, Galloway J, Klimont Z, Winiwarter W','2008','How a century of ammonia synthesis changed the world','<i>Nature Geoscience</i> 1, 636–639.',D_('10.1038/ngeo325'),'People fed by synthetic nitrogen'),
ref('Smil V','1999','Detonator of the population explosion','<i>Nature</i> 400, 415.',D_('10.1038/22672'),'The view that ammonia set off the growth'),
ref('Gollin D, Hansen CW, Wingender A','2018','Two blades of grass: the impact of the Green Revolution','NBER working paper 24744.',U_('https://www.nber.org/papers/w24744'),'Better harvests cut population growth'),
simple('Our World in Data, '+A('https://ourworldindata.org/how-many-people-does-synthetic-fertilizer-feed','How many people does synthetic fertilizer feed?')+'; '+A('https://ourworldindata.org/grapher/birth-rate-vs-death-rate','births and deaths')+'; '+A('https://ourworldindata.org/grapher/cereal-yield','cereal yields')+'; '+A('https://ourworldindata.org/grapher/daily-per-capita-caloric-supply','calories')+'; '+A('https://ourworldindata.org/grapher/share-cereals-animal-feed','cereals fed to animals')+'.','','The country figures behind the tab')),
sub('Found on JSTOR, not yet read'),P('We searched the titles in JSTOR’s catalog for work on this question. These look the most useful. Nothing on the page rests on them yet.'),refs(
ref('Sarkar NK','1951','A note on abridged life tables for Ceylon, 1900–1947','<i>Population Studies</i>.',U_('https://www.jstor.org/stable/2172394'),'Would check the early life expectancy figures'),
ref('Langford C, Storey P','1993','Sex differentials in mortality early in the twentieth century: Sri Lanka and India compared','<i>Population and Development Review</i>.',U_('https://www.jstor.org/stable/2938437'),'Compares the two directly'),
ref('Jayasuriya L','2001','The evolution of social policy in Sri Lanka 1833–1970: the British colonial legacy','<i>Journal of the Royal Asiatic Society of Sri Lanka</i>.',U_('https://www.jstor.org/stable/23731388'),'May have spending on health and schools'),
ref('Casinader R','1995','Making Kerala model more intelligible: comparisons with Sri Lankan experience','<i>Economic and Political Weekly</i>.',U_('https://www.jstor.org/stable/4403512'),'A second place that did well while poor'),
ref('Shanmugaratnam N','1981','Impact of plantation economy and colonial policy on Sri Lanka peasantry','<i>Economic and Political Weekly</i>.',U_('https://www.jstor.org/stable/4369436'),'What the estates did to rice farmers'),
ref('Mahalanobis PC, Mukherjea R, and others','1946','A sample survey of after-effects of the Bengal famine of 1943','<i>Sankhyā</i>.',U_('https://www.jstor.org/stable/25047881'),'A survey made soon after the famine')),
sub('What The Economic Weekly printed'),refs(
simple('Economic development of Ceylon. <i>The Economic Weekly</i>, 5 April 1952.','https://www.epw.in/journal/1952/14/special-articles/economic-development-ceylon.html','The population forecast; births and deaths, 1948–50'),
simple('Ceylon’s search for rice. <i>The Economic Weekly</i>, 12 July 1952.','https://www.epw.in/journal/1952/28/weekly-notes/ceylon-s-search-rice.html','Rice imports in 1951'),
simple('Ceylon: economy and population pressure. <i>The Economic Weekly</i>, 15 August 1953.','https://www.epw.in/journal/1953/32-33-34/book-reviews/ceylon-economy-and-population-pressure.html','Population growth, 1931–51'),
simple('Fertility pattern of women in some rural centres of West Bengal. <i>The Economic Weekly</i>, 29 September 1956.','https://www.epw.in/journal/1956/39/special-articles/fertility-pattern-women-some-rural-centres-west.html','Children per mother in Jalpaiguri'),
simple('P. K. Ray, Glimpses of Ceylon’s economy. <i>The Economic Weekly</i>, July 1959.','https://www.epw.in/journal/1959/28-29-30/special-articles/glimpses-ceylon-s-economy.html','Rice grown and imported, 1951–57; the yield forecast'),
simple('Pravin M. Visaria, Five Bengal villages (book review). <i>The Economic Weekly</i>, 25 November 1961.','https://www.epw.in/journal/1961/47/book-reviews/five-bengal-villages-study-change-25-years.html','Villages beside Sriniketan, 1933 and 1957'),
simple('Family planning in West Bengal. <i>The Economic Weekly</i>, 4 August 1962.','https://www.epw.in/journal/1962/31/calcutta-letter/family-planning-west-bengal.html','Family planning centres in 1962')),
sub('How British newspapers told it'),refs(
simple('Financial Times, 28 December 2022. Sri Lanka farmers count the cost of government fertiliser ban.','https://www.ft.com/content/27a4fa03-74d7-409a-89e6-0f0391786c3e','Only the headline was seen'),
simple('Financial Times, 5 May 2023. Benjamin Parkin, Sri Lanka’s farmers learn lessons from organic debacle.','','Read in a copy on another site'),
simple('The Economist, October 2021. A rush to farm organically has plunged Sri Lanka’s economy into crisis.','','Not read. Known only from a summary')),
sub('To cite this page'),P('<i>Bengal’s Way Out: West Bengal and Bangladesh against Java and Central Thailand</i> (2026). Written by Claude, directed by Taranga.'))])

OWN={'life-expectancy':'life expectancy before 1960','electoral-democracy-index':'Electoral democracy index, V-Dem','rice-production':'Rice production','children-per-woman-un':'Children per woman','cumulative-co-emissions':'Cumulative CO₂ emissions','fossil-fuels-per-capita':'Fossil fuels per person','gdp-per-capita-maddison-project-database':'Income per person, Maddison Project','installed-solar-pv-capacity':'Installed solar capacity','land-area-km':'Land area','land-use-over-the-long-term':'Land use over the long term','mean-body-mass-index-bmi-in-adult-males':'Body-mass index, men','mean-body-mass-index-bmi-in-adult-women':'Body-mass index, women','nitrogen-fertilizer-application-per-hectare-of-cropland':'Nitrogen fertilizer per hectare','phosphate-application-per-hectare-of-cropland':'Phosphate per hectare','potash-fertilizer-application-per-hectare-of-cropland':'Potash per hectare','per-capita-energy-stacked':'Energy per person, by source','population':'Population','rice-yields':'Rice yields','share-electricity-solar':'Share of electricity from solar'}
WBN={'NY.GDP.PCAP.PP.KD':'income per person, constant prices','NY.GDP.PCAP.PP.CD':'income per person, current prices','SP.POP.TOTL':'population','SP.POP.0014.TO.ZS':'share of children','SP.DYN.CDRT.IN':'deaths per 1,000','SP.DYN.CBRT.IN':'births per 1,000','NE.EXP.GNFS.ZS':'exports','NE.GDI.TOTL.ZS':'investment','SL.AGR.EMPL.ZS':'farm workers','NV.IND.MANF.ZS':'manufacturing','NY.ADJ.SVNG.GN.ZS':'adjusted net savings','EN.ATM.PM25.MC.M3':'fine dust in the air','SP.DYN.LE00.IN':'life expectancy, Sri Lanka tab','SH.DYN.MORT':'deaths before age five, Sri Lanka tab','SE.ADT.LITR.FE.ZS':'women who can read, Sri Lanka tab','AG.LND.FRST.ZS':'forest, Sri Lanka tab'}
def build():
    src=open('build/data.py').read()+open('build/biomass.py').read()+open('build/world.py').read()
    wb=sorted({c for c in re.findall(r"'([A-Z]{2}\.[A-Z0-9]+(?:\.[A-Z0-9]+)+)'",src)}); miss=set(wb)^set(WBN); assert not miss,miss
    ow=sorted(set(re.findall(r"\b(?:ows?|L)\('([a-z][a-z0-9-]{4,})'",src))|set(re.findall(r'owid/([a-z0-9-]+)\.csv',src))|set(re.findall(r"\b[NPK]='([a-z-]{12,})'",src))|{'mean-body-mass-index-bmi-in-adult-males','mean-body-mass-index-bmi-in-adult-women'})
    assert set(ow)==set(OWN),set(ow)^set(OWN)
    files=[('build/world.py','Runs the 105-country regression'),('build/data.py','Reads <code>raw/</code> and <code>data/</code>, and writes every chart’s numbers'),('build/marriage.py','Tests the marriage and growth hypothesis'),('build/growth.py','The Marriage and growth tab, drawn by <code>growth.js</code>'),('build/haber.py','Tables for the Haber-Bosch tests. <code>haber2.py</code>, <code>haber3.py</code> and <code>haberdata.py</code> add the timing, North Korea and the charts’ numbers'),('build/haberpage.py','The Haber-Bosch tab, drawn by <code>haber.js</code>'),('build/epw.py','Counts words in the weekly’s titles'),('build/bolpur.py','The From Bolpur tab'),('build/weekly.py','The Weekly tab, drawn by <code>weekly.js</code>'),('build/biomass.py','Estimates the weight of people, livestock and wild mammals'),('build/page.py','All text of the story, the layout and the final file'),('build/lanka.py','The Sri Lanka tab: its text and the order of its charts'),('build/tabs.py','The Methods, Code guide and References tabs'),('build/lib.js','Drawing: axes, lines, bars, tooltips and tables'),('build/figs.js','One short entry for each chart'),('build/check.js','Looks for overlaps, gaps and bad numbers'),('build/shot.js','Runs the checks in Chrome and takes screenshots')]
    F=T('What each file does',['File','Job'],[[f'<code>{a}</code>',b] for a,b in files])
    c=CODE.replace(T('What each file does',['File','Job'],'@FILES@'),F).replace('@CAUSALMAN@',E(open('build/causal-man.txt').read().rstrip())).replace('@JSTORMAN@',E(open('build/jstor-man.txt').read().rstrip())).replace('@STUDY@',E(open('studies/synthetic-main.study').read().replace('../../bengal/','../').strip()))
    r=REFS.replace('@WB@',''.join(f'<li>{A("https://data.worldbank.org/indicator/"+k,k)} {WBN[k]}</li>' for k in wb)).replace('@OW@',''.join(f'<li>{A("https://ourworldindata.org/grapher/"+k,OWN[k])}</li>' for k in ow))
    assert '@' not in re.sub(r'<[^>]+>','',r) and '@FILES@' not in c; return METHODS,c,r
CSS='''
.head{padding-top:36px}.eq{margin:18px 0 22px;max-width:46em;border-top:1px solid var(--grid);border-bottom:1px solid var(--grid);padding:12px 0}.eq p{margin:0}.eq p:first-child{font-size:19px;line-height:1.5;overflow-wrap:anywhere}.eq .note{margin-top:6px}
.man{margin:0 0 22px}.man summary{font-size:16px}pre{margin:14px 0 22px;padding:14px 16px;background:var(--panel);border:1px solid var(--grid);overflow-x:auto;font:14px/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;max-width:100%}code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.9em;overflow-wrap:anywhere}pre code{font-size:1em;overflow-wrap:normal}
.refs{margin:20px 0 0;padding-left:28px;max-width:50em}.refs li{margin:0 0 16px;overflow-wrap:anywhere}.use{display:block;color:var(--soft);font-size:15px}.codes{padding-left:20px;columns:22em;column-gap:40px;font-size:15px;max-width:60em}.codes li{margin:0 0 7px;break-inside:avoid;overflow-wrap:anywhere}
.tw+.prose,pre+.prose{margin-top:24px}.prose+h3.sub{margin-top:36px}.tabs{overflow-x:auto}.tabs button{white-space:nowrap}@media (min-width:900px){.tabs{flex-wrap:wrap;gap:0 24px}}
'''
