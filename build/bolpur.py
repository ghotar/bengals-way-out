# The From Bolpur tab: one town, then the two Bengals, then the ground. page.py adds it. Charts are in figs.js under names that start with bp.
def build(fig,two,p,sec,leg):
    B3=leg(('WB','Birbhum (Bolpur)'),('BD','Chapai Nawabganj (Nachole)'),('CT','Kamphaeng Phet'));R3=leg('WB','BD','CT')
    def tab(cap,head,rows): return '<div class="tw" tabindex="0"><table class="big"><caption>'+cap+'</caption><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in head)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td data-l="{h}: ">{x}</td>' for h,x in zip(head[1:],r[1:]))+'</tr>' for r in rows)+'</tbody></table></div>'
    S=[]
    S.append(('town','The town',sec('bp-town','In 1921 Bolpur’s countryside still had fewer people than in 1872',
    p('Bolpur is a small railway town in Birbhum district, about 150 km from Kolkata. In 1872 a deadly fever, probably malaria, was reaching its edge. The people around Bolpur thinned out. They were not back to the 1872 level until some time after 1921.',
    'The census of 1951 looked back and gave other reasons too: indigo had died out, and the trade in lac, a resin, had decayed. It said people returned after 1931 because of Rabindranath Tagore’s university at Santiniketan, and the new rice and oil mills.'),
    two(fig('bpdens','The land around Bolpur lost 15% of its people, then filled','People per km², Bolpur police station area','Converted from people per square mile. The 1872 census was the first and may have missed people, so the real fall could be larger. Source: Census of India 1951.'),
    fig('bptown','The town itself took off after 1951','People living in Bolpur town, thousands','It grew by 58% between 1951 and 1961 alone. Town limits may have changed. Source: census figures collected on Wikipedia.')))))
    S.append(('life','Birth and death',sec('bp-life','In 12 of 41 recorded years, the district buried more people than were born',
    p('This is what a trap looks like from close up. In a good year births ran ahead of deaths. Then came fever, a failed harvest or influenza, and the gain was gone. In 1919 more than one person in 15 died.',
    'In 1943, the year of the Bengal famine, deaths passed births again. Between 1925 and 1940 about one baby in five died before its first birthday: 161 to 228 of every 1,000, depending on the year.'),
    fig('bpvital','Bad years wiped out the good ones','Births and deaths registered per 1,000 people a year, Birbhum district, 1901 to 1945','No figures were found for 1921 to 1923 and 1944, so the lines cross those gaps. Many births and deaths were never registered, so the true rates were higher. Source: Bengal district statistics and public health reports, collected in the Colonial records tab.',leg(('NE','Births'),('WB','Deaths'))),
    tab('Then and now in Bolpur’s district',['Measure','Then','Now'],[
    ('People per km²','208 (1931)','771 (2011)'),
    ('Babies dying in their first year, per 1,000 births','161 to 228 (1925–40)','No district figure found'),
    ('Births in a clinic or hospital','not found','90% (2019–21)'),
    ('Children too short for their age','not found','37% (2019–21)'),
    ('Women aged 20 to 24 who married before 18','not found','50% (2019–21)'),
    ('Women with anemia','not found','78% (2019–21)')]),
    p('So the trap is gone, but not all of its marks. Births no longer race against burials. Yet half of young women still married as girls, and more than a third of small children are stunted.',
    '<b>People tried to change this long before 1950.</b> In 1922 Tagore started a rural institute at Sriniketan, beside Bolpur, with the Englishman Leonard Elmhirst. It ran clinics, night schools and cooperatives, and worked on soil erosion. By 1952 it covered 76 villages and claimed a very large fall in malaria. But surveys of four villages nearby found deep poverty in 80% of homes in 1933, and still in 72% in 1957. A reviewer doubted the second one.'))))
    S.append(('twins','Its twins',sec('bp-twins','Two places like Bolpur took different roads',
    p('Nachole is in Bangladesh, about 140 km to the northeast. Kamphaeng Phet is in Thailand. All three grow rice on old raised ground. The great difference was how many people were already there, counted over all land, because old farmland figures do not exist for all three.'),
    two(fig('bppeople','Birbhum was full when Kamphaeng Phet was nearly empty','People per km² of all land, census counts','Kamphaeng Phet had 8 people per km² in 1947, and Birbhum had 235 in 1951. No matching figures for Nawabganj before 1991 were found. Source: censuses.',B3),
    fig('bpincome','The two Bengal districts began level in 1990 and grew faster','Income per person, 2021 international dollars. Each gridline step is a multiple','District values are modelled from coarser records. Use them for broad comparison, not for a single year. Source: gridded income data, converted by this project.',B3)),
    p('In 1990 a person in Kamphaeng Phet earned almost four times as much as a person in Birbhum. By 2024 it was less than twice as much. Room to spread gave Thailand a head start. It did not decide the finish.'))))
    S.append(('region','The two Bengals',sec('bp-region','One step up: the two Bengals were equally crowded in 1950, and Central Thailand was not',
    p('A town cannot build a dam, end a famine or open a border. For that we have to look at the whole region. In 1950 West Bengal and Bangladesh each fed almost 500 people from a square kilometer of farmland. Central Thailand fed 174.',
    'Then the borders did their work. Partition cut Bengal in two in 1947. The two halves got different governments, and Bangladesh went through a war in 1971 and a famine in 1974. Even so, both ended up in much the same place: smaller families, longer lives and higher incomes.'),
    two(fig('bpcrowd','West Bengal has four times as many people on its farmland as in 1950, and Bangladesh almost five','People per km² of farmland. Each gridline step is a multiple','Farmed land, not all land that could be farmed. Source: FAO, census and UN figures, combined by this project.',R3),
    fig('bpbirths','Families shrank on both sides of the border','Children per woman','Thailand as a whole stands in for Central Thailand. Source: census and survey estimates for West Bengal; UN for the others.',leg('WB','BD',('CT','Thailand')))),
    p('How they got out is the subject of the <a href="#story">Main story</a>. The short answer is fewer births, safer childhoods, better seeds, and a great deal of fossil energy.'))))
    S.append(('ground','The ground',sec('bp-ground','Beneath it all: Bolpur is not on the young delta',
    p('Bengal is often pictured as one flat green delta. It is not. The rivers built it in layers, and Bolpur stands on an old one. The ground there is red, hard and iron-rich. Where the cover has been washed away it breaks into small ravines that people call <i>khoai</i>. Tagore wrote about them.',
    'Nachole stands on the Barind, a raised block of old clay. At Kamphaeng Phet, old river terraces with the same kind of iron-rich layers lie west of the town. So these three really are alike in their ground, more than any of them is like the wet delta near Kolkata.'),
    fig('bpground','Old raised ground and young river plain, side by side','A simplified slice through Bengal from west to east','A sketch. It is not to scale, and heights are greatly exaggerated. Nachole lies well to the north of Bolpur.'),
    tab('What the ground allows',['','Old raised ground','Young river plain'],[
    ('Where','Bolpur, Nachole, parts of Kamphaeng Phet','The delta south of Kolkata, and most of Bangladesh'),
    ('How it formed','Laid down in the Ice Age or earlier, then weathered and cut by rain','Laid down since, and still renewed by floods'),
    ('Soil','Often poor and sticky. Some of it grew rice only when manured, as the 1951 census noted','Fresh silt. The best of it needed no manure'),
    ('Water','Rain runs off, and clay slows the refilling of wells','Plenty, and often too much'),
    ('Danger','Drought and falling wells','Floods, storms and salt'),
    ('Arsenic in shallow wells','About 1% of wells in some Barind and Madhupur districts','Up to about 90% of wells in the worst districts')]),
    p('<b>To grow more, people had to bring water to this ground.</b> For Birbhum that was the Mayurakshi dam, opened in 1955, and later wells. Now about 55% of its farmland is irrigated. On the Barind, where rain had allowed one crop a year, it was deep wells from the mid-1980s. At Nachole the water table has fallen from 3.5 meters in 1980 to 25 meters in 2017.',
    'So the ground still sends a bill. The way out of the trap here runs on pumped water, and on this kind of ground the water returns slowly.'))))
    S.append(('sum','Putting it together',sec('bp-sum','What each level can tell us',
    tab('Three levels, three questions',['Level','The question it answers','What we found'],[
    ('The town','Did life get better for people here?','Yes. Bad years no longer cancel the good ones. But child marriage and stunting remain common'),
    ('The region','What did governments, borders and markets do?','Two Bengals with different histories both escaped, later than Thailand'),
    ('The ground','What was possible, and what does it cost?','Old raised ground can carry far more people than it did, but only with water brought to it')]),
    p('<b>Geology sets the limits, but it does not choose the path.</b> Bolpur and Kamphaeng Phet have similar ground, and yet one was crowded in 1950 and the other was almost empty. Geology alone cannot explain that difference.',
    '<b>What is weak here.</b> Few figures exist for Bolpur itself, so most numbers are for its district. We found little on Nachole before 1991. Three places cannot prove a cause. They can show where to look.'))))
    nav=''.join(f'<li><a href="#bp-{i}">{t}</a></li>' for i,t,_ in S)
    return '<div class="head"><h1>Start in Bolpur</h1><p class="lede">Big questions are easier to see from one small place. This tab begins with a town, steps back to the two Bengals, and ends with the ground beneath them.</p><nav aria-label="On this tab"><ul>'+nav+'</ul></nav></div>'+''.join(b for _,_,b in S)
