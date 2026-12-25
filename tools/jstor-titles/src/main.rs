//! Reads JSTOR's metadata file (JSON lines, gzipped or plain) and picks out
//!   1. every item in the Economic and Political Weekly or The Economic Weekly
//!   2. items from any other source whose title bears on our questions
//! Usage: jstor-titles <file.jsonl.gz> <output folder>
//! One thread unzips; the others parse. The file is never held in memory whole.
use flate2::read::MultiGzDecoder;
use regex::Regex;
use serde::Deserialize;
use serde_json::Value;
use std::collections::BTreeMap;
use std::fs::File;
use std::io::{BufReader, BufWriter, Read, Write};
use std::sync::{mpsc, Arc, Mutex};

const CHUNK: usize = 4 << 20;

// (tag, words to look for, phrases to blank out first because they mislead)
const TOPICS: &[(&str, &str, &str)] = &[
    ("food", r"famin|starvation|hunger|food ?grain|\bfood\b|public distribution|ration shop|rationing|scarcity", r"food for thought"),
    ("rice", r"\brice\b|paddy|\bcrops?\b|agricultur|agrarian|\bfarm|harvest|green revolution|\bwheat\b|peasant|sharecrop|bargadar|tenancy|land reform|cultivat|high.yield", ""),
    ("fert", r"fertili[sz]er|\burea\b|sindri|\bmanure", ""),
    ("water", r"irrigat|groundwater|\bwater|\bdams?\b|\bcanals?\b|river|tube.?well|\bDVC\b|damodar", ""),
    ("people", r"population|\bbirths?\b|fertility|family planning|contracept|sterili[sz]ation|demograph|\bcensus\b", r"population of the working|\bbirths? of|fertility of (the )?soil|census of manuf"),
    ("health", r"\bhealth\b|mortality|\bdeaths?\b|malaria|nutrition|disease|epidemic|cholera|tuberculosis|\bcovid|pandemic|life expectancy|hospital|medical", ""),
    ("women", r"\bwom[ae]n|gender|marriage|dowry|\bgirls?\b|literacy|\beducation|schools?\b", ""),
    ("income", r"poverty|\bpoor\b|national income|per capita|inequalit|economic growth|living standard|standard of living|\bGDP\b|income distribution", r"standard (&|and) poor"),
    ("energy", r"\bcoal|\boil\b|petrol|\bpower (?:sector|supply|shortage|generation|crisis|projects?|plants?|tariff|failure|reform)|electric|\benergy|solar|nuclear power|natural gas", r"(edible|castor|vegetable|mustard|groundnut|palm) oil|oil.?seeds?"),
    ("env", r"\bforest(?:s|ry)?\b|environment|ecolog|climate change|pollution|deforest|biodivers|wildlife|\bsoil", ""),
    ("shock", r"flood|cyclone|drought|earthquake|tsunami|refugee|partition|disaster", r"operation flood"),
    ("vote", r"election|elector|\bpolls?\b|\bvot(?:e|es|ing|ers?)\b|left front|\bCPI|trinamool|congress party", ""),
];
const PLACES: &[(&str, &str, &str)] = &[
    ("WB", r"west bengal|calcutta|kolkata|birbhum|santiniketan|singur|nandigram|naxalbari|sundarban|damodar", ""),
    ("BD", r"bangla ?desh|east pakistan|east bengal|dacca|dhaka", ""),
    ("SL", r"sri ?lanka|ceylon|colombo|jaffna|\bLTTE", r"colombo plan"),
    ("CT", r"thailand|\bthai\b|bangkok|\bsiam\b", ""),
    ("JV", r"indonesia|\bjava\b|jakarta|djakarta|sukarno|suharto", ""),
    ("BENGAL", r"\bbengal\b", r"(west|east) bengal|bay of bengal|bengal tigers?"),
];
// The hypotheses themselves. These count wherever the title is set.
const IDEAS: &[(&str, &str, &str)] = &[
    ("malthus", r"malthus|population pressure|carrying capacity|overpopulation|agricultural involution|population growth and (agricultur|economic|food|land)|boserup", ""),
    ("transition", r"demographic transition|fertility (decline|transition)|mortality (decline|transition)", ""),
    ("marriage", r"age (at|of) (first )?marriage|(early|child) marriages?\b|son preference|sex preference|missing women|marriage patterns?", ""),
    ("rice-economy", r"green revolution|miracle rice|high.yielding variet|rice econom|(rice|paddy) yields?", ""),
    ("fossil", r"fossil.fuels?.{0,40}(growth|econom|agricultur|food)|energy.{0,30}economic growth|haber.bosch|nitrogen(ous)? fertili[sz]er", ""),
    ("buddhist-school", r"(buddhis[mt]|monaste?r|monastic|temple).{0,40}(literacy|education|school)|(literacy|education|school).{0,40}(buddhis[mt]|monaste?r|monastic)", ""),
];

struct Rule { tag: &'static str, hit: Regex, not: Option<Regex> }
fn rules(l: &[(&'static str, &str, &str)]) -> Vec<Rule> {
    let re = |p: &str| Regex::new(&format!("(?i){p}")).expect("pattern");
    l.iter().map(|(t, h, n)| Rule { tag: t, hit: re(h), not: (!n.is_empty()).then(|| re(n)) }).collect()
}
fn tags(rs: &[Rule], title: &str) -> Vec<&'static str> {
    rs.iter().filter(|r| r.hit.is_match(title) && match &r.not {
        Some(n) => r.hit.is_match(&n.replace_all(title, " | ")),
        None => true,
    }).map(|r| r.tag).collect()
}

/// Only what is needed to decide. Everything else in the line is skipped.
#[derive(Deserialize)]
struct Light { #[serde(default)] title: Option<String>, #[serde(default)] is_part_of: Option<String> }

struct Row { epw: bool, ours: bool, cells: Vec<String> }
#[derive(Default)]
struct Out { lines: u64, bad: u64, rows: Vec<Row> }

struct Finder { topics: Vec<Rule>, places: Vec<Rule>, ideas: Vec<Rule>, markup: Regex, space: Regex }
impl Finder {
    fn new() -> Self {
        Finder { topics: rules(TOPICS), places: rules(PLACES), ideas: rules(IDEAS),
            markup: Regex::new(r"</?[A-Za-z][^>]*>").unwrap(), space: Regex::new(r"\s+").unwrap() }
    }
    fn line(&self, raw: &[u8], out: &mut Out) {
        if raw.iter().all(u8::is_ascii_whitespace) { return }
        out.lines += 1;
        // a line whose title is not plain text falls back to the slower general reader
        let (title, part) = match serde_json::from_slice::<Light>(raw) {
            Ok(l) => (l.title.unwrap_or_default(), l.is_part_of.unwrap_or_default()),
            Err(_) => match serde_json::from_slice::<Value>(raw) {
                Ok(v) if v.is_object() => (text(&v["title"]), text(&v["is_part_of"])),
                _ => { out.bad += 1; return }
            },
        };
        let epw = matches!(part.trim(), "Economic and Political Weekly" | "The Economic Weekly");
        let title = self.markup.replace_all(&title, "");
        let title = self.space.replace_all(title.trim(), " ");
        let (p, i) = (tags(&self.places, &title), tags(&self.ideas, &title));
        if !epw && p.is_empty() && i.is_empty() { return }
        let t = tags(&self.topics, &title);
        let ours = !i.is_empty() || (!p.is_empty() && !t.is_empty());
        if !epw && !ours { return }
        let Ok(v) = serde_json::from_slice::<Value>(raw) else { out.bad += 1; return };
        let mut cells: Vec<String> = ["item_id", "ithaka_doi", "published_date", "is_part_of", "issue_volume", "issue_number", "content_type", "content_subtype"]
            .iter().map(|k| text(&v[*k])).collect();
        cells.push(title.into_owned());
        cells.push(text(&v["creators_string"]));
        cells.push(text(&v["review_required"]));
        for g in [t, p, i] { cells.push(g.join(" ")) }
        out.rows.push(Row { epw, ours, cells });
    }
}
fn text(v: &Value) -> String {
    match v {
        Value::Null => String::new(),
        Value::String(s) => s.clone(),
        Value::Array(a) => a.iter().map(text).collect::<Vec<_>>().join("; "),
        o => o.to_string(),
    }
}
fn csv_line(w: &mut impl Write, cells: &[String]) -> std::io::Result<()> {
    let q: Vec<String> = cells.iter().map(|c| if c.contains([',', '"', '\n', '\r']) { format!("\"{}\"", c.replace('"', "\"\"")) } else { c.clone() }).collect();
    writeln!(w, "{}", q.join(","))
}

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let a: Vec<String> = std::env::args().collect();
    if a.len() != 3 { eprintln!("usage: jstor-titles <file.jsonl.gz> <output folder>"); std::process::exit(2) }
    let start = std::time::Instant::now();
    let mut magic = [0u8; 2];
    let zipped = File::open(&a[1])?.read(&mut magic)? == 2 && magic == [0x1f, 0x8b];
    let file = BufReader::with_capacity(1 << 20, File::open(&a[1])?);
    let mut input: Box<dyn Read> = if zipped { Box::new(MultiGzDecoder::new(file)) } else { Box::new(file) };

    let workers = std::thread::available_parallelism()?.get().saturating_sub(2).max(1);
    let (tx, rx) = mpsc::sync_channel::<(usize, Vec<u8>)>(workers * 2); // bounded, so memory stays small
    let rx = Arc::new(Mutex::new(rx));
    let pool: Vec<_> = (0..workers).map(|_| {
        let rx = Arc::clone(&rx);
        std::thread::spawn(move || {
            let (f, mut done) = (Finder::new(), Vec::new());
            loop {
                let got = rx.lock().unwrap().recv();
                let Ok((n, buf)) = got else { return done };
                let mut out = Out::default();
                for l in buf.split(|b| *b == b'\n') { f.line(l, &mut out) }
                done.push((n, out));
            }
        })
    }).collect();

    let (mut rest, mut n, mut bytes) = (Vec::new(), 0usize, 0u64);
    loop {
        let mut buf = std::mem::take(&mut rest);
        let got = input.by_ref().take(CHUNK as u64).read_to_end(&mut buf)?; // a cut-off download stops here with an error
        bytes += got as u64;
        if got > 0 {
            match buf.iter().rposition(|b| *b == b'\n') {
                Some(i) => rest = buf.split_off(i + 1),
                None => { rest = buf; continue } // a line longer than one chunk
            }
        }
        if !buf.is_empty() { tx.send((n, buf))?; n += 1 }
        if got == 0 { break }
    }
    drop(tx);
    let mut parts = Vec::new();
    for t in pool { parts.extend(t.join().map_err(|_| "a worker stopped")?) }
    parts.sort_by_key(|p| p.0); // keep the file's own order

    let dir = std::path::Path::new(&a[2]);
    std::fs::create_dir_all(dir)?;
    let make = |f: &str| File::create(dir.join(f)).map(BufWriter::new);
    let (mut e, mut o) = (make("jstor-epw-all.csv")?, make("jstor-other-journals.csv")?);
    let (mut ei, mut oi) = (make("jstor-epw-ids.txt")?, make("jstor-other-ids.txt")?);
    let head: Vec<String> = "item_id,doi,date,source,volume,issue,type,subtype,title,authors,needs_review,subjects,places,ideas".split(',').map(String::from).collect();
    csv_line(&mut e, &head)?; csv_line(&mut o, &head)?;
    let (mut lines, mut bad, mut ne, mut nei, mut no) = (0, 0, 0, 0, 0);
    let (mut years, mut sources) = (BTreeMap::<String, u32>::new(), BTreeMap::<String, u32>::new());
    for (_, p) in parts {
        lines += p.lines; bad += p.bad;
        for r in p.rows {
            if r.epw {
                ne += 1; csv_line(&mut e, &r.cells)?;
                *years.entry(r.cells[2].chars().take(4).collect()).or_default() += 1;
                if r.ours { nei += 1; writeln!(ei, "{}", r.cells[0])? }
            } else {
                no += 1; csv_line(&mut o, &r.cells)?; writeln!(oi, "{}", r.cells[0])?;
                *sources.entry(r.cells[3].clone()).or_default() += 1;
            }
        }
    }
    for w in [&mut e, &mut o, &mut ei, &mut oi] { w.flush()? }
    println!("{lines} lines, {:.1} GB unzipped, {bad} unreadable, {:.1} seconds", bytes as f64 / 1e9, start.elapsed().as_secs_f64());
    println!("EPW: {ne} items, {nei} of them on our questions; years {:?}", years);
    let mut s: Vec<_> = sources.into_iter().collect(); s.sort_by(|a, b| b.1.cmp(&a.1));
    println!("Other sources: {no} items on our questions; most common {:?}", &s[..s.len().min(15)]);
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    fn run(l: &str) -> Out { let mut o = Out::default(); Finder::new().line(l.as_bytes(), &mut o); o }
    #[test] fn keeps_every_epw_item() { let o = run(r#"{"item_id":"1","title":"Money","is_part_of":"Economic and Political Weekly"}"#); assert!(o.rows[0].epw && !o.rows[0].ours) }
    #[test] fn ignores_a_mention_of_epw() { assert!(run(r#"{"title":"On the Economic and Political Weekly","is_part_of":"X"}"#).rows.is_empty()) }
    #[test] fn needs_place_and_subject() {
        assert!(run(r#"{"title":"Rice in Peru"}"#).rows.is_empty());
        assert!(run(r#"{"title":"Thai Art"}"#).rows.is_empty());
        assert_eq!(run(r#"{"title":"<em>Rice</em> in\n Thailand, \"now\""}"#).rows[0].cells[8], "Rice in Thailand, \"now\"");
    }
    #[test] fn ideas_count_anywhere() { assert!(run(r#"{"title":"Malthus in Africa"}"#).rows[0].ours) }
    #[test] fn misleading_phrases() {
        let f = Finder::new();
        assert!(tags(&f.topics, "Operation Flood").is_empty());
        assert_eq!(tags(&f.topics, "Operation Flood and the 1978 floods"), ["shock"]);
        assert!(tags(&f.places, "Bay of Bengal").is_empty());
        assert_eq!(tags(&f.places, "Rural West Bengal"), ["WB"]);
    }
    #[test] fn odd_lines() { assert_eq!(run("{broken").bad, 1); assert_eq!(run(r#"{"title":["Rice","Java"],"is_part_of":null}"#).rows.len(), 1); assert_eq!(run("  ").lines, 0) }
}
