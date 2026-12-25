# The Economic Weekly and EPW tab. page.py adds it. Counts come from epw.py by way of data.py; the drawing is in weekly.js.
def build(fig,two,p,sec,leg,topics,heads):
    opts=''.join(f'<option value="{i}">{t}</option>' for i,t in enumerate(topics))
    S=[('wall','Every issue',sec('wk-wall',heads['wall'],
    p('Each square is one issue of <i>The Economic Weekly</i> or, from August 1966, the <i>Economic and Political Weekly</i>. Each row is a year, and time runs from January on the left to December on the right. Pick a subject. The darker the square, the larger the share of that issue’s titles on it.',
    'Point at a square, or tap it, to see the date and the counts. The link opens that issue’s contents page on the magazine’s own site.'),
    '<div class="ctl"><label for="wkTopic">Subject</label> <select id="wkTopic">'+opts+'</select></div><div id="wkOut" class="wkout" aria-live="polite">Choose a square.</div>',
    fig('wkwall','One square for each issue, 1949 to 2026','Share of titles on the chosen subject','Double issues get one square. Gaps are weeks without an issue, or issues missing from the magazine’s own list: 1958, 1963 and the first half of 1966. A pale square with no color had no title on the subject.'),
    '<h3 class="sub">The full list</h3>'+p('Every issue, with its date and, in brackets, its number of titles. Each one links to its contents page.')+'<div id="wkList"></div>')),
    ('measures','Our measures',sec('wk-measures',heads['measures'],p(*heads['measures_p']),
    fig('wktopics','What the titles were about','Titles per 100, five-year average. Each chart has its own scale','A title counts once for each subject whose words it contains. The dot marks the peak. Company accounts and statistics pages are left out.'))),
    ('places','Our places',sec('wk-places',heads['places'],p(*heads['places_p']),
    fig('wkplaces','How often each place was in a title','Titles per 1,000, five-year average','Indonesia stands in for Java. The magazine is Indian, so West Bengal is home news and the others are foreign news.',l=leg('WB','BD',('SL','Sri Lanka'),('CT','Thailand'),('JV','Indonesia'))))),
    ('words','The words',sec('wk-words',heads['words'],p(*heads['words_p']),
    fig('wkwords','The words that marked each decade','Words much more common in that decade’s titles than in the rest. Larger means more titles','Found by a formula and not by choice: words are ranked by how far their use in the decade exceeds their use in all other decades. Names of columns, months and very short words are left out.'))),
    ('real','Talk and fact',sec('wk-real',heads['real'],p(*heads['real_p']),
    fig('wkreal','Titles above, what was measured below','Titles per 100, five-year average, against the measure for India','The two lines share the years and nothing else. A match in time does not show that either one caused the other. Sources: titles counted by this project; World Bank; FAO.'))),
    ('limits','Limits',sec('wk-limits','What titles can and cannot tell us',
    p('<b>A title is a hint.</b> An article on rice may have a title that never says so, and a clever title may say nothing at all. We counted titles and did not read the articles behind them.',
    '<b>Attention is not importance.</b> The magazine changed too. It began as a business weekly and became a journal of social science, so a rise can come from the magazine and not from the country.',
    '<b>Why the titles are not printed here.</b> The magazine’s terms do not allow its content to be shown in public without written permission. So this tab shows our own counts and links to the original pages.',
    '<b>The scans contain errors.</b> Some early titles were misread by a machine. Those will be missed by the counting. We read 240 sorted titles by hand and about 1 in 20 was off the subject. We then fixed the most common causes. Dates of 27 issues are our estimates, because the site’s own dates were out of order or missing.')))]
    nav=''.join(f'<li><a href="#wk-{i}">{t}</a></li>' for i,t,_ in S)
    return '<div class="head"><h1>'+heads['h1']+'</h1><p class="lede">'+heads['lede']+'</p><nav aria-label="On this tab"><ul>'+nav+'</ul></nav></div>'+''.join(b for _,_,b in S)
CSS='''.wkout{font-size:15px;min-height:3.2em;margin:6px 0 0;max-width:60em}.wkout b{margin-right:6px}#wkTopic{font:inherit;min-height:44px;color:var(--ink);background:var(--bg);border:1px solid var(--mute);padding:4px 8px}
#wkList details{border-bottom:1px solid var(--grid);margin:0}#wkList summary{font-size:15px;text-decoration:none;color:var(--ink)}#wkList h4{margin:10px 0 2px;font-size:15px}#wkList ol{list-style:none;margin:0 0 14px;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:0 16px;font-variant-numeric:tabular-nums}#wkList li a{display:inline-block;padding:5px 0}
.wkcell{cursor:pointer}.wkw{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:22px 18px}.wkw h4{margin:0 0 6px;font-size:15px;border-top:1px solid var(--ink);padding-top:6px}.wkw span{display:block;line-height:1.25;overflow-wrap:anywhere}'''
