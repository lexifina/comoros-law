"""Appends the Constitution of the Union of the Comoros of 2018 to the comoros-law repository (append-only: one new
commit on top of the current branch head).

    python -X utf8 tools/constitution/append.py --repo DIR [--pdf FILE | --fetch] [--check] [--dry-run]

Source: the French text adopted by the referendum of 30 July 2018 and in force since 6 August 2018 (article 117: in
force on the proclamation of the official results). Its only copy found online is a facsimile (image PDF, 38 pages)
of the official referendum booklet "Projet de révision de la Constitution de l'Union des Comores du 23 décembre 2001,
révisée en 2009 et en 2013", published by the Association des Cours constitutionnelles francophones (ACCF) and
mirrored byte for byte by the Digithèque MJP (SHA-256 below). No later revision was found.

1. Reads constitution-2018.txt next to this script: the text of that facsimile transcribed page by page and checked
   against the page images; one paragraph per block, page numbers and the title page left out.
   --pdf FILE checks a local copy of the facsimile against PDF_SHA256; --fetch downloads it from SOURCE_URL first.
2. Writes constitution/constitution-2018/: README.md, preambule.md and art-001.md ... art-122.md. Each article file
   is "# Article N", then the Titre/Chapitre/Section headings it falls under, then its paragraphs.
3. Commits constitution/constitution-2018/ and tools/constitution/ with the author AUTHOR, committer
   Lexifina <comoros-law@lexifina.com>, dated noon Indian/Comoro on the in-force day, with In-force/Source/Kind
   trailers. --dry-run writes the files only. --check compares the written files with the transcription
   (whitespace-normalised) and prints "N/N match".
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXT = HERE / 'constitution-2018.txt'
DEST = 'constitution/constitution-2018'
SOURCE_URL = 'https://cdn.accf-francophonie.org/2019/03/comores-consitution-2018.pdf'
MIRROR_URL = 'https://mjp.univ-perp.fr/constit/km2018.pdf'
PDF_SHA256 = '9d94be8f559bb9a6e8e2665f7655bb8f9e8704cdb78de49726f96ad34bc20bba'
IN_FORCE = '2018-08-06'
DATE = '2018-08-06T12:00:00+03:00'
AUTHOR = ('Constitution du 6 août 2018', 'constitution-2018@accf-francophonie.org.invalid')
COMMITTER = ('Lexifina', 'comoros-law@lexifina.com')
ARTICLES = 122

ART = re.compile(r'^Article (\d+)\s*[:;]?$')
STRUCT = re.compile(r'^(TITRE|CHAPITRE|Section)\b')


def parse(text):
    paras = [p.strip() for p in text.split('\n\n') if p.strip()]
    assert paras[0] == 'PREAMBULE', paras[0]
    preamble, articles, plan = [], {}, []
    cur = {'TITRE': None, 'CHAPITRE': None, 'Section': None}
    num = None
    for p in paras[1:]:
        m = ART.match(p)
        s = STRUCT.match(p)
        if m:
            num = int(m.group(1))
            assert num == len(articles) + 1, f'article {num} out of order'
            articles[num] = {'heads': [v for v in cur.values() if v], 'paras': []}
            for k in plan:
                if k['first'] is None:
                    k['first'] = num
        elif s:
            kind = s.group(1)
            cur[kind] = p
            if kind == 'TITRE':
                cur['CHAPITRE'] = cur['Section'] = None
            elif kind == 'CHAPITRE':
                cur['Section'] = None
            plan.append({'kind': kind, 'head': p, 'first': None})
        elif num is None:
            preamble.append(p)
        else:
            articles[num]['paras'].append(p)
    assert len(articles) == ARTICLES, len(articles)
    assert all(a['paras'] for a in articles.values())
    for i, k in enumerate(plan):  # last article under each heading
        nxt = [q['first'] for q in plan[i + 1:] if q['kind'] in {'TITRE': ('TITRE',), 'CHAPITRE': ('TITRE', 'CHAPITRE'),
                                                                   'Section': ('TITRE', 'CHAPITRE', 'Section')}[k['kind']]]
        k['last'] = (nxt[0] - 1) if nxt else ARTICLES
    return preamble, articles, plan


LABEL = {'TITRE': 'Titre', 'CHAPITRE': 'Chapitre', 'Section': 'Section'}


def article_md(n, a):
    lines = [f'# Article {n}', '']
    for h in a['heads']:
        lines.append(f'{LABEL[h.split()[0]]} : {h}')
    if a['heads']:
        lines.append('')
    return '\n'.join(lines + ['\n\n'.join(a['paras']), ''])


def readme_md(plan, text_sha):
    rows = '\n'.join(f'| {"&nbsp;" * {"TITRE": 0, "CHAPITRE": 4, "Section": 8}[k["kind"]]}{k["head"]} | '
                     f'{k["first"]}–{k["last"]} |' for k in plan)
    return f"""# Constitution de l'Union des Comores du 6 août 2018

- Source : fac-similé publié par l'Association des Cours constitutionnelles francophones (ACCF), <{SOURCE_URL}> ; le même fichier figure sur la Digithèque MJP, <{MIRROR_URL}>
- Date : {IN_FORCE} (article 117 : la Constitution entre en vigueur « à la date de proclamation des résultats officiels » du référendum du 30 juillet 2018, proclamés le 6 août 2018)
- Couche texte : transcription du fac-similé (PDF image de 38 pages), relue sur les images des pages
- Unités : préambule et {ARTICLES} articles

Texte adopté par le référendum du 30 juillet 2018 (« Approuvez-vous le projet portant révision de la Constitution du 23 décembre 2001, révisée en 2009 et en 2013 ? »). Il abroge et remplace les dispositions de la Constitution du 23 décembre 2001 révisée qui lui sont contraires (article 117). Aucune révision postérieure n'a été trouvée : c'est le texte en vigueur au 9 décembre 2026.

Le fac-similé reproduit la brochure officielle « Projet de révision de la Constitution de l'Union des Comores du 23 décembre 2001, révisée en 2009 et en 2013 » (Union des Comores), c'est-à-dire le texte soumis au référendum. Aucune copie du Journal officiel n'a pu être consultée en ligne.

## Conventions

- `preambule.md`, puis un fichier par article (`art-001.md` … `art-{ARTICLES:03d}.md`), avec la numérotation et les intitulés du texte ; sous le titre de chaque article, les intitulés (titre, chapitre, section) dont il relève.
- « Article N : » devient `# Article N` ; la page de titre et les numéros de page sont omis.
- Les apostrophes sont uniformisées (’). L'orthographe et la ponctuation du texte sont conservées (par exemple « procedure », « rîtes Chafiites », « la Ligues des États arabes »).

## Empreintes

| Fichier | SHA-256 |
|---|---|
| `comores-consitution-2018.pdf` (ACCF ; identique à `km2018.pdf` de la Digithèque MJP) | `{PDF_SHA256}` |
| `tools/constitution/constitution-2018.txt` (transcription) | `{text_sha}` |

Reconstruction : `python -X utf8 tools/constitution/append.py --repo . --fetch`.

## Plan

| Intitulé | Articles |
|---|---|
{rows}
"""


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def write(repo, text):
    preamble, articles, plan = parse(text)
    out = repo / DEST
    out.mkdir(parents=True, exist_ok=True)
    files = {'README.md': readme_md(plan, hashlib.sha256(text.encode('utf-8')).hexdigest()),
             'preambule.md': '# PREAMBULE\n\n' + '\n\n'.join(preamble) + '\n'}
    for n, a in articles.items():
        files[f'art-{n:03d}.md'] = article_md(n, a)
    for name, body in files.items():
        (out / name).write_text(body, encoding='utf-8', newline='\n')
    return preamble, articles


def check(repo, text):
    preamble, articles, _ = parse(text)
    out = repo / DEST
    ok = 0
    for n, a in articles.items():
        body = (out / f'art-{n:03d}.md').read_text(encoding='utf-8').split('\n')
        assert body[0] == f'# Article {n}'
        paras = [l for l in body[1:] if l.strip() and not re.match(r'^(Titre|Chapitre|Section) : ', l)]
        ok += norm(' '.join(paras)) == norm(' '.join(a['paras']))
    pre = (out / 'preambule.md').read_text(encoding='utf-8').split('\n', 1)[1]
    pre_ok = norm(pre) == norm(' '.join(preamble))
    extra = sorted(p.name for p in out.glob('art-*.md') if int(p.stem[4:]) > ARTICLES)
    print(f'{ok}/{len(articles)} match; preamble {"match" if pre_ok else "DIFFERS"}; extra files: {extra or "none"}')
    return ok == len(articles) and pre_ok and not extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--pdf', type=Path, help='local copy of the facsimile to check')
    ap.add_argument('--fetch', action='store_true', help='download the facsimile from SOURCE_URL and check it')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    if a.fetch:
        data = urllib.request.urlopen(urllib.request.Request(SOURCE_URL, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read()
    elif a.pdf:
        data = a.pdf.read_bytes()
    else:
        data = None
    if data is not None:
        got = hashlib.sha256(data).hexdigest()
        if got != PDF_SHA256:
            sys.exit(f'facsimile sha256 {got} != {PDF_SHA256}')
        print('facsimile sha256 ok')
    text = TEXT.read_text(encoding='utf-8')
    repo = a.repo.resolve()
    if a.check:
        sys.exit(0 if check(repo, text) else 1)
    write(repo, text)
    if not check(repo, text):
        sys.exit('written files do not match the transcription')
    if a.dry_run:
        return
    msg = f"""Constitution de l'Union des Comores du 6 août 2018

Constitution adoptée par le référendum du 30 juillet 2018 (révision de la Constitution du 23 décembre 2001, révisée en 2009 et en 2013), en vigueur le 6 août 2018, date de la proclamation des résultats officiels (article 117). Préambule et {ARTICLES} articles en sept titres, transcrits du fac-similé de la brochure officielle soumise au référendum, publié par l'Association des Cours constitutionnelles francophones (ACCF) ; même fichier sur la Digithèque MJP. Aucune révision postérieure trouvée. Ajoute tools/constitution/append.py, qui recrée ce commit.

Kind: constitution
In-force: {IN_FORCE}
In-force-evidence: article 117 (entrée en vigueur à la proclamation des résultats officiels du référendum) ; résultats proclamés le 6 août 2018
Source: {SOURCE_URL}
Source: {MIRROR_URL}
Publisher: Association des Cours constitutionnelles francophones (copie)
Text-layer: ocr
Text-as-of: {IN_FORCE}
Source-status: secondary copy (facsimile of the official referendum text)
"""
    env = dict(os.environ, GIT_AUTHOR_NAME=AUTHOR[0], GIT_AUTHOR_EMAIL=AUTHOR[1], GIT_AUTHOR_DATE=DATE,
               GIT_COMMITTER_NAME=COMMITTER[0], GIT_COMMITTER_EMAIL=COMMITTER[1], GIT_COMMITTER_DATE=DATE)
    git = ['git', '-C', str(repo), '-c', f'user.name={COMMITTER[0]}', '-c', f'user.email={COMMITTER[1]}']
    subprocess.run(git + ['add', '--sparse', '--', DEST, 'tools/constitution'], check=True, env=env)
    subprocess.run(git + ['commit', '-q', '-F', '-'], input=msg.encode('utf-8'), check=True, env=env)
    print(subprocess.run(git + ['rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip())


# ---------------------------------------------------------------------------------------------------------------
# Textes de référence nommés par le préambule (attachement aux droits définis par ces instruments) :
# la Charte des Nations Unies, la Déclaration universelle des droits de l'homme et la Charte africaine des droits de
# l'homme et des peuples, en français (langue officielle de l'ONU et de l'Union africaine).
#
#     python -X utf8 tools/constitution/append.py --international
#
# Télécharge les pages officielles (INTL) et écrit international/<nom>/ : preambule.md, art-NNN.md (un fichier par
# article), structure.md (titres de chapitres et de parties, avec l'article qu'ils précèdent) et README.md.
# Contrôle : chaque fichier figure dans le texte de la page et les fichiers mis bout à bout égalent ce texte
# (« N/N »). Un commit par instrument, Kind: reference ; date d'auteur : midi le jour d'adoption ou d'entrée en
# vigueur (avant 1970 : 1970-01-01, la vraie date dans le message).
# ---------------------------------------------------------------------------------------------------------------
import html as _html

INTL = {
    'charter-of-the-united-nations': dict(
        url='https://www.un.org/fr/about-us/un-charter/full-text', pre='Préambule', end='\nOrganes principaux\n',
        art=r'Article (\d+)', head=r'^Chapitre [IVX]+\s*:', title='Charte des Nations Unies',
        about='Signée à San Francisco le 26 juin 1945 ; entrée en vigueur le 24 octobre 1945. Texte français (l\'un des '
              'cinq textes faisant également foi), tel que publié par l\'Organisation des Nations Unies.'),
    'universal-declaration-of-human-rights': dict(
        url='https://www.un.org/fr/about-us/universal-declaration-of-human-rights', pre='Préambule',
        end="\nDéclaration universelle des droits de l'homme\nTexte de la Déclaration", art=r'Article (\d+|premier)',
        head=None, title="Déclaration universelle des droits de l'homme",
        about="Adoptée par l'Assemblée générale des Nations Unies, résolution 217 A (III), Paris, 10 décembre 1948. "
              "Texte français publié par l'Organisation des Nations Unies."),
    'african-charter-on-human-and-peoples-rights': dict(
        url='https://achpr.au.int/fr/charter/charte-africaine-des-droits-de-lhomme-et-des-peuples', pre='Preambule',
        end='\nfr\nRatification Table:', art=r'ARTICLE (\d+)', head=r'^(?:PREMIERE|DEUXIEME|TROISIEME) PARTIE|^CHAPITRE ',
        title="Charte africaine des droits de l'homme et des peuples",
        about="Adoptée à Nairobi le 27 juin 1981 par la Conférence des chefs d'État et de gouvernement de l'OUA ; "
              "entrée en vigueur le 21 octobre 1986. Texte français publié par la Commission africaine des droits de "
              "l'homme et des peuples."),
}
_BLOCK = r'</?(?:p|div|br|h[1-6]|li|ul|ol|tr|td|th|table|section|article|header|footer|nav)[^>]*>'


def _page_text(raw):
    s = raw.decode('utf-8', 'replace')
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', '', s)
    s = re.sub(r'(?i)' + _BLOCK, '\n', s)
    s = _html.unescape(re.sub(r'<[^>]+>', '', s)).replace('\u00a0', ' ')
    return '\n'.join(line.strip() for line in s.split('\n') if line.strip())


def _units(m, t):
    a = t.index('\n%s\n' % m['pre']) + 1
    body = t[a:t.index(m['end'], a)]
    art = re.compile(r'^%s$' % m['art'])
    isHead = (lambda x: bool(re.match(m['head'], x))) if m['head'] else (lambda x: False)
    files, heads, cur, pend = {}, [], 'preambule', []
    buf = {'preambule': []}
    labels = {'preambule': 'Préambule'}
    for line in body.split('\n')[1:]:
        mm = art.match(line)
        if mm:
            n = 1 if mm.group(1) == 'premier' else int(mm.group(1))
            cur = 'art-%03d' % n
            labels[cur] = line
            buf[cur] = []
            heads += ['- %s (avant l\'%s)' % (h, line.lower() if n != 1 else 'article premier') for h in pend]
            pend = []
        elif isHead(line):
            pend.append(line)
        else:
            buf[cur].append(line)
    for k, lines in buf.items():
        files[k] = '# %s\n\n%s\n' % (labels[k], '\n\n'.join(lines))
    if heads:
        files['structure'] = '# Structure\n\n' + '\n'.join(heads) + '\n'
    order = ['preambule'] + sorted(k for k in files if k.startswith('art-'))
    drop = [m['pre']] + [labels[k] for k in order[1:]]
    src_lines = [x for x in body.split('\n') if x not in drop and not isHead(x)]
    src = re.sub(r'\s+', ' ', ' '.join(src_lines)).strip()
    got = [re.sub(r'\s+', ' ', files[k].split('\n', 1)[1]).strip() for k in order]
    ok = sum(1 for g in got if g in src)
    return files, ok, len(order), ' '.join(got) == src


def international():
    import datetime
    root = Path(__file__).resolve().parents[2]
    for name, m in INTL.items():
        req = urllib.request.Request(m['url'], headers={'User-Agent': 'Mozilla/5.0'})
        raw = urllib.request.urlopen(req, timeout=120).read()
        files, ok, n, equal = _units(m, _page_text(raw))
        print('%s: %d/%d units match; whole text equal: %s' % (name, ok, n, equal))
        if ok != n or not equal:
            sys.exit(1)
        files['README'] = ('# %s\n\nTexte de référence nommé par le préambule de la Constitution de l\'Union des Comores '
                           '(attachement aux droits qu\'il définit). Ce n\'est pas un texte de droit comorien.\n\n'
                           '- %s\n- Source : <%s>, consultée le %s ; sha256 de la page : %s\n- Un fichier par unité : '
                           'préambule et articles%s.\n') % (
            m['title'], m['about'], m['url'], datetime.date.today().isoformat(), hashlib.sha256(raw).hexdigest(),
            ', structure.md (titres de parties et de chapitres)' if 'structure' in files else '')
        d = root / 'international' / name
        d.mkdir(parents=True, exist_ok=True)
        for k, v in files.items():
            (d / (k + '.md')).write_text(v, encoding='utf-8', newline='\n')


if __name__ == '__main__' and '--international' in sys.argv:
    international()
elif __name__ == '__main__':
    main()
