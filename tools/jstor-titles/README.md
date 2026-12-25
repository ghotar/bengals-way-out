# jstor-titles

A small Rust program that reads JSTOR's metadata file and picks out:

1. every item in the *Economic and Political Weekly* (EPW) or *The Economic Weekly*
2. items from any other source whose title bears on the questions in "Bengal's Way Out"

You can also give it your own keywords.

It reads titles, authors, dates and journal names. It does not read or download any articles, and it does not use the internet when it runs.

## Run it

You need [Rust](https://rustup.rs) and JSTOR's metadata file (`jstor_metadata_<date>.jsonl.gz`). You get that file from [JSTOR's text analysis page](https://www.jstor.org/ta-support/metadata), after signing in and accepting its terms. Leave it zipped.

From this folder:

    cargo build --release
    ./target/release/jstor-titles jstor_metadata_2026-12-24.jsonl.gz results

The first argument is the metadata file. The second is the folder for the results. **Files there with the same names are replaced.** To read the manual page, run `man ./jstor-titles.1`.

## Use your own keywords

Without options, the program uses its built-in word lists. To search for something else, give keywords on the command line, in a file, or both:

    jstor-titles -k Bolpur -k "malaria + bengal" metadata.jsonl.gz results
    jstor-titles -f words.txt metadata.jsonl.gz results

A keyword file has one keyword per line. Blank lines and lines that start with `#` are skipped:

    # disease in Bengal
    malaria + bengal
    famin*

| You write | It finds titles with |
|---|---|
| `malaria` | the whole word, in any case |
| `birth rate` | that exact phrase |
| `famin*` | any word that starts this way, such as famine or famines |
| `malaria + bengal` | both, in any order |

A title is kept if **any** of your keywords matches. Your keywords replace the built-in lists, and all sources are searched. Put quotes around a keyword that has a space or a `*`.

The results go to `keyword-matches.csv` and `keyword-ids.txt`, so the usual four files are not touched. The last column of the CSV says which keywords matched. The program also prints a count for each keyword.

## What it writes without keywords

| File | What it holds |
|---|---|
| `jstor-epw-all.csv` | Every EPW item |
| `jstor-epw-ids.txt` | IDs of EPW items on our questions |
| `jstor-other-journals.csv` | Items from other sources on our questions |
| `jstor-other-ids.txt` | IDs of those items |

The ID files have one JSTOR item ID per line, for requesting full texts from JSTOR.

Both CSV files have the same columns: `item_id`, `doi`, `date`, `source`, `volume`, `issue`, `type`, `subtype`, `title`, `authors`, `needs_review`, `subjects`, `places`, `ideas`. Dates are as JSTOR gives them, and some are incomplete, such as `1934-10-0`. `needs_review` means JSTOR has marked the item as needing its review before it releases the full text.

## How it chooses

An item is **EPW** if its journal name is exactly one of the two names above. An article that only mentions EPW does not count.

An item is **on our questions** if its title has either:

- a word for one of our places **and** a word for one of our subjects, or
- one of our ideas, wherever it is set

| Group | Tags |
|---|---|
| Subjects | `food` `rice` `fert` `water` `people` `health` `women` `income` `energy` `env` `shock` `vote` |
| Places | `WB` West Bengal, `BD` Bangladesh, `BENGAL` Bengal with no side named, `SL` Sri Lanka, `CT` Thailand, `JV` Indonesia |
| Ideas | `malthus` `transition` `marriage` `rice-economy` `fossil` `buddhist-school` |

The word lists are `TOPICS`, `PLACES` and `IDEAS` at the top of `src/main.rs`. Each entry has a tag, the words to look for, and phrases to ignore. For example, "Operation Flood" is ignored because it was a dairy scheme. For a one-off search, use `-k` or `-f`. To change the built-in lists, edit them, run the tests and build again.

## How it works

One thread unzips the file and cuts it into blocks of about 4 MB at line ends. The other threads read the blocks and check the titles. Only a few blocks are in memory at once, so the unzipped file never has to fit. Results are put back in the file's own order, so two runs give identical files.

If the download was cut off, the program stops with an error and writes nothing. Lines it cannot read are counted and reported.

## Tests

    cargo test

Twelve tests check the built-in lists, your own keywords, the keyword file, the options, and broken or odd lines.

Results on the file dated 24 December 2026, on an 8-core Mac mini with 8 GB of memory:

| Check | Result |
|---|---|
| Records read | 12,728,403 (13.9 GB unzipped) |
| Time | 17 to 23 seconds |
| Unreadable records | 0 |
| EPW items | 69,409, from 1966 to 2018 |
| EPW items on our questions | 454 |
| Items from other sources | 9,227 |
| Separate Python check of the EPW items | Same items, titles and dates |
| Second run | All four files identical |
| Six test keywords, checked in Python | Every match agrees, and none is missing among the EPW items |

A made-up 1.1 GB file used about 380 MB of memory at its peak.

## Limits

- It matches words in titles only. Some picks are off the subject, such as a paper on palm weevils in Indonesia, and a relevant article with a vague title is missed.
- The word lists are almost all English, so titles in other languages are mostly missed.
- 59 EPW items have no title in JSTOR's file. They are in the full list, but cannot be sorted by subject.
- The separate check covers the EPW list, not the choice of items from other sources.
- The file has no EPW items before 1966 or after 2018.

## Private use

The program can be shared. **Keep its results and the metadata file private, outside this repository**, because JSTOR's terms cover them. Counts made from them can be shared.

## Credit

Written by Claude, directed by Taranga. MIT license, as in the main folder. It uses the `flate2`, `serde`, `serde_json` and `regex` packages.
