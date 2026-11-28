# Comoros: law history in git

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/effort-dark.svg">
<img alt="Comorian law in this repository: what it holds, changes by the year they took effect, completeness against the official sources, and the correctness of what is held" src="data/effort-light.svg" width="880">
</picture>

The Comoros' law as a git history, on the design every country here shares: one file per unit, one commit per version on the day recorded for it, and the record that made each change as the commit's author. It holds the text of 225 Comorian laws, codes, decrees, orders and central-bank regulations (one file per article), with the Comoros' treaty actions, a short catalogue of its laws and facts about its legal system. `git blame` names the law behind every line; `git log` lists every version; picking a date gives the law as it stood that day.

Part of [lexifina/global-law](https://github.com/lexifina/global-law), one git history for every country's law: this is the Comoros' national law, which global-law reads at `comoros/national/acts/`. En français : [README.fr.md](README.fr.md).

**What is in it now:** 225 texts with their article files: 16 codes in [`codes/`](codes/), 109 laws in `lois/` (among them about 40 laws authorising the ratification of treaties), 6 ordonnances, 30 decrees, 11 orders, 2 colonial deliberations and 51 regulations, instructions and circulars of the Banque centrale des Comores in [`bcc/`](bcc/), 1844 to 2026, taken from the Assemblée de l'Union's Recueil des textes législatifs (1979 to 2005), the Banque centrale's compilations, FAOLEX and WIPO Lex copies and the Finance Ministry's site; [`STRUCTURE.md`](STRUCTURE.md) gives the layout. Besides the law text, [`un-treaties/`](un-treaties/README.md) records the Comoros' 55 actions (20 signatures, 19 accessions, 15 ratifications and 1 acceptance) on 40 multilateral treaties deposited with the UN Secretary-General, on 38 days from 9 December 1975 to 4 June 2021; [`wipo-treaties/`](wipo-treaties/README.md) holds WIPO Lex's record of 41 treaties the Comoros has joined or signed, one version each; [`catalogue/`](catalogue/README.md) lists the 11 laws WIPO Lex records for the Comoros (title, subject, dates and link), among them the 2018 Constitution; and [`legal-system/`](legal-system/README.md) holds 13 files of facts about the state from Wikidata, in one version; they are not law. [`REPRODUCE.md`](REPRODUCE.md) says how the files were made.

**Where the law text comes from.** The Ministry of Justice publishes laws at [justice.gouv.km](https://justice.gouv.km), but its legal notice forbids reproducing its content without prior authorisation, so nothing is taken from it, and the Journal officiel is not online. The texts here come from the Recueil des textes législatifs d'ordre général (1979 to 30 September 2005) compiled by the Assemblée de l'Union with UNDP, from the two compilations of the Banque centrale des Comores (its 2015 Recueil on its own site, and an earlier edition), from copies of the official texts kept by FAOLEX and WIPO Lex, and from the laws the Finance Ministry publishes. Copies taken from third-party sites (FAOLEX, WIPO Lex, and comores-droit.com, now down, read through the Internet Archive) are marked `Source-status: secondary copy` in each commit. The Comoros are a member of OAPI, and under the Bangui Agreement (Annex VII, article 6) official legislative texts are not protected by copyright. Not here yet: the 2018 Constitution in French (only English translations are online; the 2001 text on WIPO Lex has a broken text layer), the Code pénal of 2020, the Code de la famille (2005) and the Code du travail (2012), whose only online copies are on justice.gouv.km or on sites that refuse automated access.

Each UN treaty is one file named from its number in the UN Treaty Collection: `un-treaties/untc-iv-11.md` is the Convention on the Rights of the Child (IV-11). WIPO Lex records are named from its ids: `wipo-treaties/treaty-19793.md` is the Paris Agreement, `catalogue/law-20721.md` the Constitution of the Union of the Comoros.

The records are in English, with names as Wikidata, the UN Treaty Collection and WIPO Lex give them.

## Questions as git commands

| Question | Command |
| --- | --- |
| Every action the Comoros took on the Convention on the Rights of the Child | `git log -p --word-diff -- un-treaties/untc-iv-11.md` |
| Which treaty action wrote each line? | `git blame un-treaties/untc-iv-11.md` |
| Every version of the Convention's record, with the day of each | `git log --format="%h %(trailers:key=In-force,valueonly,separator=) %an" -- un-treaties/untc-iv-11.md` |
| The record as it stood on 1 January 1992 | `python tools/on.py 1992-01-01 un-treaties untc-iv-11` |

**Outside git**, we also host this record publicly, for free:

- **[Ask Claude about the Comoros](https://global-law.lexifina.com/v1/try_claude?country=comoros)**: opens Claude with a first question ready.
- **[Ask ChatGPT](https://global-law.lexifina.com/v1/try_chatgpt?country=comoros)**: the same question in ChatGPT.
- **[Search the Comoros' record on our site](https://lexifina.com/law?country=comoros&q=Rights+of+the+Child)**: a search for "Rights of the Child" in its catalogue of titles, no account needed.
- **[Developer REST API](https://global-law.lexifina.com/v1/search_law?query=Rights+of+the+Child&jurisdiction=comoros)**: the same search as JSON, with no key. See the [documentation here](https://lexifina.com/api/global-law).

Both assistants read the record through the free Global law connector (MCP, `https://global-law.lexifina.com/mcp`); the first time, the chat gives you the link that adds it. Ask in English or in French.

**Host it yourself easily.** All it takes is git and Python, and the tools run on your machine:

```sh
git clone --depth 1 https://github.com/lexifina/global-law && cd global-law
python3 tools/countries.py add comoros/national/acts
python3 tools/law.py show 2026-01-01 comoros/national/acts/un-treaties/untc-iv-11.md
```

Opened in Claude Code, Cursor, VS Code or Codex, the clone also starts a local MCP server with the same tools ([MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md)).

## Dates

Each commit is dated at noon, Indian/Comoro, on the day recorded for the entry, and carries it in its `In-force:` trailer:

- a UN treaty action, by the day the UN Treaty Collection records for it (signature, ratification, accession or acceptance); it is the day of the action, not the day the treaty came into force for the Comoros;
- a WIPO Lex treaty, by the Comoros' ratification, accession or similar instrument (37 of 41), else its entry into force for the Comoros, else its signature;
- a catalogue law, by the date WIPO Lex records (promulgation, entry into force, commencement or adoption, in that order); WIPO Lex dates the Law of 5 July 1844 on patents to 1884, and the title's 1844 is used;
- git cannot store dates before 1970, so the 7 earlier commits (catalogue laws of 1844 to 1965) are dated from 1970-01-01, one second apart, with the real day in `In-force:`. Ask for a date with `tools/on.py`, not `git log --before`.

Each UN treaty action is credited to the action (`Ratification: Convention on the Rights of the Child ...`), each WIPO Lex treaty to the treaty, and catalogue entries to their day (`Catalogue entries of 2018-08-06`), each with an e-mail address that cannot exist; these are records, not laws. The first version of each treaty list, and the Wikidata facts (one version, dated 30 October 2026, the day they were read), are credited to the publisher, `Lexifina (compiled from Wikidata, the UN Treaty Collection and WIPO Lex)` (`Kind: publisher`). The committer is Lexifina.

## How it is checked

- `tools/check_repo.py` reads every version back from git on the day it took effect and on the day before and compares it with the corpus, whose hash is in `data/corpus.sha256`; it also checks that every commit's trailers parse, that `main` has no merge commits and that no commit is dated in the future. [`REPRODUCE.md`](REPRODUCE.md) records 79 versions read back with no mismatch.
- `tools/build.py` writes the history from that one corpus file, and the same corpus gives the same commit hashes; no second build has been compared yet.
- Only facts are taken from the sources: each file holds a name, dates and the page they came from, and no text of any law or treaty.
- [vulnerabilities/](vulnerabilities/): possible drafting mistakes in this law, found by global-law's detectors and checked by hand. Not run yet.

## What it does not show

- **Most law text.** 225 texts so far, mostly those FAOLEX and WIPO Lex keep (environment, land, fisheries, health, investment, customs, intellectual property); no constitution, and scanned texts without a usable text layer are held (no OCR). Dates are the date of each text (or of its promulgation decree): the Journal officiel day is not given by these sources. The catalogue is the short list WIPO Lex holds, mostly intellectual-property laws, several of them French laws applied in the colony; it is not a list of the Comoros' statutes.
- **Most treaty actions.** The UN list covers the 78 status pages read, and WIPO Lex lists only the treaties it tracks; bilateral treaties are not here.
- **Reservations and declarations.** The treaty files give names and dates only.
- **A dated history of the facts.** Wikidata keeps none, and it can be incomplete or wrong.

## Sources

| Source | Kind | Past versions | Notes |
| --- | --- | --- | --- |
| [United Nations Treaty Collection](https://treaties.un.org/) | Status pages of multilateral treaties deposited with the UN Secretary-General | yes, each action on its day | Facts only: treaty names and the dates of the Comoros' actions; read on 29 October 2026 |
| [WIPO Lex](https://www.wipo.int/wipolex/en/members/profile/KM) (World Intellectual Property Organization) | Member profile: catalogue of laws, treaty actions | no, one record per law or treaty | Titles, subjects, dates and links; no text; read on 30 October 2026 |
| [FAOLEX](https://faolex.fao.org/) (FAO Legal Database) | Copies of official texts (PDF with the publisher's text layer) | one version per text | Law text; secondary copy; read on 26 November 2026 |
| [WIPO Lex](https://www.wipo.int/wipolex/en/members/profile/KM) laws | Copies of official texts (PDF) | one version per text | Law text (intellectual property laws); secondary copy; read on 26 November 2026 |
| Assemblée de l'Union, *Recueil des textes législatifs d'ordre général, 1979 - 30 septembre 2005*, tome I | Official compilation (PDF with text layer), copy published by comores-droit.com, read through the [Internet Archive](http://web.archive.org/web/20240621190600/http://www.comores-droit.com/wp-content/dossier/Recueil.pdf) (site down) | one version per text, as compiled | Law text; dated by the promulgation decree, the adoption formula or the Recueil's table; read on 27 November 2026 |
| [Banque centrale des Comores](https://banque-comores.km/page/show/textes-reglementaires-de-la-bcc) | *Recueil des textes relatifs à l'exercice des activités bancaires et financières* (10/12/2015) and an earlier edition (copy on comores-droit.com via the Internet Archive) | one version per text | Laws, decrees, regulations, instructions and circulars; texts dated by their signature formula; individual measures (approvals, appointments) left out; read on 27 November 2026 |
| comores-droit.com (down; [Internet Archive](http://web.archive.org/web/2024/http://www.comores-droit.com/)) | Copies of official texts (PDF) | one version per text | Law text; secondary copy; read on 27 November 2026 |
| [Ministère des Finances](https://finances.gouv.km/) | Official texts it publishes | one version per text | Finance laws with their promulgation decrees; read on 26 November 2026 |
| [Wikidata](https://www.wikidata.org/wiki/Q970) | Facts about the state (CC0), not law | no, one reading | Read on 30 October 2026 |

## Licence

See [`LICENSE`](LICENSE). The law texts are official texts, not protected by copyright (Bangui Agreement, Annex VII, article 6), credited to FAOLEX, WIPO Lex and the Finance Ministry; the Wikidata facts are CC0 1.0; from the UN Treaty Collection only facts are taken, the treaty names and the dates of treaty actions, credited to its status pages; WIPO Lex content is under CC BY 4.0, and only facts are copied from it. Lexifina's history, commit messages, tables and tools are CC0 1.0.

No AI model wrote, translated or corrected legal text; the scripts were written by an AI model, and no model runs when the history is built (see [`REPRODUCE.md`](REPRODUCE.md)).

## Visualisations

- [visualisations/](visualisations/): charts drawn from this repository. Not drawn yet.

## More

From [lexifina/global-law](https://github.com/lexifina/global-law):

- [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md): every feature, and what every corpus must support (`git blame`, `law.py`, the MCP tools)
- [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md): questions and answers · [CONTRIBUTING.md](https://github.com/lexifina/global-law/blob/main/CONTRIBUTING.md): proposing changes · [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md): the MCP server · [REPRODUCE.md](https://github.com/lexifina/global-law/blob/main/REPRODUCE.md): how it was built · [CHANGELOG.md](https://github.com/lexifina/global-law/blob/main/CHANGELOG.md)
- [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md): how current each corpus is · [Monitoring](https://github.com/lexifina/global-law/tree/main/monitoring): whether updates are running · [WATCHING.md](https://github.com/lexifina/global-law/blob/main/WATCHING.md): how each official source is watched for changes
- [performance/](https://github.com/lexifina/global-law/tree/main/performance): how fast the tools are, measured
- [visualisations/](https://github.com/lexifina/global-law/tree/main/visualisations): charts and bridges across the world's law
- [Vulnerabilities](https://github.com/lexifina/global-law/tree/main/vulnerabilities): mistakes in legislation as published

Internet Archive copies of justice.gouv.km (the live site is never contacted): 2 acts carry a `Source-copy: Internet Archive` trailer; the history was rebuilt once to insert them by date.
