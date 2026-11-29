# -*- coding: utf-8 -*-
"""v135.1 (29 Nov 2026): "Families in this chapter".

David: give each era chapter a short index so readers can find their own name.

At the end of each chapter (after "What we still don't know") a small box lists the
family surnames that appear in the chapter's text, each linking to the first paragraph
where the family appears. It is computed from the built page, so it stays right as the
text changes.

The names and their spellings are the AFRP clan rosters', read from the book's own table
("The eight clans and their families", chapter 8), so the index and the table always
agree. The book writes names with diacritics and in several spellings, so each roster
name has a few written forms (VARIANTS). A name is matched with a capital letter, as a
whole word, and (for names that are also first names) only where it does not stand
before another name, so "Farḥāt Ziadeh" counts for Ziadeh and not for Farhat.

Left out on purpose:
- names that are mostly first names in the book (Hanna, George, Elias, Ibrahim ...);
  a scan cannot tell the family from the man;
- Caddura and Sheheen: Cadora and Shāhīn are the book's two main authorities, cited
  on almost every page, so a scan would list them everywhere;
- the authors' own names (John Mogannam, David Saah) and the roster table itself.

Scanned: story and evidence paragraphs and entry openings. Not scanned: figures, their
captions and SVG text, the "What the scholars say", "What we have found" and "What we
still don't know" boxes. Called from build_v5.py after modern.finish(); the later steps
(restore_svg, post_restore_fixes, restyle, reader) leave paragraphs and this box alone.
"""
import html as _html
import re
import unicodedata

MARK = '<div class="famidx">'

# Roster names left out of the scan (see the docstring).
SKIP = {'Hanna', 'George', 'Elias', 'Ibrahim', 'Ali', 'David', 'Isaac', 'Easa', 'Abed',
        'Khalil', 'Mousa', 'Butros', 'Boulus', 'Habib', 'Farah', 'Mitri', 'Saleh', 'Tawfiq',
        'Hassan', 'Bishara', 'Mansoor', 'Shihadeh', 'Saba', 'Jubran', 'Saman', 'Nasir',
        'Ghattas', 'Freij', 'Amireh', 'Martha', 'Sheik', 'Caddura', 'Sheheen', 'Elfar',
        'Abdelnour', 'Rizkallah', 'Milhim', 'Nasra', 'Salti', 'Hani', 'Baba', 'Khamis', 'Raya',
        'Omran', 'Rabah', 'Michael', 'Mubarik', 'Natour', 'Iqal'}

# Other written forms of a roster name, after accents and ʿayn are taken off.
VARIANTS = {
    'Ajlouny': ['Ajlouny', 'Ajlouni', 'Ajluni', 'Ajlunis', 'Ajlounys'],
    'Akel': ['Akel', 'Aql', 'Ackall', 'Ikal'],
    'Bateh': ['Bateh', 'Batteh', 'Batehs'],
    'Farhat': ['Farhat'],
    'Ziadeh': ['Ziadeh', 'Ziyada', 'Ziyadeh'],
    'Ghanayem': ['Ghanayem', 'Ghanayim'],
    'Hishmeh': ['Hishmeh', 'Hishmehs', 'Hishma', 'Heshmy'],
    'Jaghab': ['Jaghab', 'Jughub'],
    'Kandah': ['Kandah', 'Qandah'],
    'Kashou': ['Kashou', 'Qashu'],
    'Kassis': ['Kassis', 'Kassees', 'Qassis', 'Kassis'],
    'Khoury': ['Khoury', 'Khuri', 'Khourys'],
    'Misleh': ['Misleh', 'Musleh'],
    'Mogannam': ['Mogannam', 'Mughannam', 'Moghannam', 'Mugannam'],
    'Rayan': ['Rayan', 'Rayyan'],
    'Salameh': ['Salameh', 'Salamy', 'Salamah'],
    'Salem': ['Salem'],
    'Shamieh': ['Shamieh', 'Shamiyeh', 'Shami'],
    'Shunnarah': ['Shunnarah', 'Shunnara'],
    'Totah': ['Totah', 'Tutah'],
    'Warra': ['Warra', 'Warrah'],
    'Zarou': ['Zarou', 'Zaru', 'Zarw'],
    'Zarour': ['Zarour', 'Zarur', 'Zarour'],
    'Odeh': ['Odeh', 'Audeh', 'Oudeh'],
    'Kawas': ['Kawas', 'Kawwas'],
    'Farmand': ['Farmand', 'Faramand'],
    'Kaibni': ['Kaibni', 'Kaabni', 'Kaibney'],
    'Muhawieh': ['Muhawieh', 'Muhawiyeh'],
    'Dabaie': ['Dabaie', 'Dibai'],
    'Danfora': ['Danfora', 'Danfoura'],
    'Ghanam': ['Ghanam', 'Ghannam'],
    'Dirbas': ['Dirbas', 'Darbas'],
    'Nazal': ['Nazal', 'Nazzal'],
    'Zaghrout': ['Zaghrout', 'Zaghrut', 'Zagroot'],
    'Saah': ['Saah'],
    'Badran': ['Badran'],
    'Hadid': ['Hadid'],
}
# Names that are also common first names: matched only where no capitalised name follows.
SURNAME_ONLY = {'Salem', 'Ziadeh', 'Farhat', 'Harb', 'Jaber', 'Khalaf', 'Khoury', 'Odeh',
                'Mogannam', 'Salameh', 'Ghanayem', 'Salah', 'Kandah', 'Badran', 'Ghanam',
                'Ganim', 'Hishmeh', 'Cook', 'Kash', 'Jaghab', 'Dirbas', 'Ayoub'}
# Phrases blanked before the scan: the authors, and men of the name who are not of the
# Ramallah family (a Nazareth miller, the Birzeit priest, al-Bira's mayor, a camp refugee),
# and Salameh the Bateh ancestor, who is a man and not the Salameh family.
NOT = [r'John Aziz Mogannam', r'John Mogannam', r'David Saah', r'Salah al-Din', r'Salah al-Dīn',
       r'Nicola Khoury of Nazareth', r'Khuri Niqula Khuri', r'Niqula Khuri', r'Ibrahim al-Tawil',
       r'Muhammad al-Araj', r'descend from Salameh', r'Muhammad Abu Salameh', r'Khuri says']


def _plain(s):
    s = re.sub(r'<sup class="cn">.*?</sup>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = _html.unescape(s)
    s = unicodedata.normalize('NFD', s)
    s = ''.join(ch for ch in s if not unicodedata.combining(ch))
    s = s.replace('ʿ', '').replace('ʾ', '').replace('ʻ', '').replace('‘', '').replace('’', '\'')
    for x in NOT:
        s = re.sub(unicodedata.normalize('NFD', x).encode('ascii', 'ignore').decode(), ' ', s)
    return re.sub(r'\s+', ' ', s)


def roster(h):
    m = re.search(r'THE EIGHT CLANS AND THEIR FAMILIES.*?<tbody>(.*?)</tbody>', h, re.S)
    assert m, 'family_index: the roster table'
    names = []
    for td in re.findall(r'<tr><td class="when">.*?</td><td>(.*?)</td></tr>', m.group(1), re.S):
        for n in td.split(','):
            n = n.strip()
            if n and n not in names:
                names.append(n)
    assert len(names) > 150, len(names)
    return names


def _patterns(names):
    out = []
    for n in names:
        if n in SKIP:
            continue
        forms = VARIANTS.get(n, [n])
        alt = '|'.join(sorted({re.escape(f) for f in forms}, key=len, reverse=True))
        tail = r'(?![\w-])'
        if n in SURNAME_ONLY:
            tail += r'(?!\s+(?:al-|el-|Abu |Abū )?[A-Z])'
        out.append((n, re.compile(r'(?<![\w])(?:' + alt + r')' + tail)))
    return out


def _excluded(ch):
    """Spans of a chapter not to scan: figures, the roster table, the closing boxes."""
    spans = []
    for pat in (r'<figure\b.*?</figure>', r'<svg\b.*?</svg>',
                r'<div class="ntwrap"><div class="nthead">THE EIGHT CLANS AND THEIR FAMILIES.*?</table>'):
        spans += [(m.start(), m.end()) for m in re.finditer(pat, ch, re.S)]
    for box in ('<div class="scholars">', '<div class="found">', '<div class="wwsdk">'):
        k = ch.find(box)
        if k >= 0:
            spans.append((k, len(ch)))
    return spans


def _box(num, items):
    links = '\u00a0· '.join('<a href="#%s">%s</a>' % (pid, name) for name, pid in items)
    return (MARK + '<h4>Families in this chapter</h4><p class="fnames">' + links + '</p>'
            '<p class="fnote">Spelled as on the AFRP clan rosters; each name goes to the first place the family appears in chapter %d.</p></div>' % num)


CSS = ('.famidx{position:relative;z-index:1;margin:-20px 0 40px 0;padding:14px 22px;border:1px solid #E4DCCB;border-left:4px solid #007A3D;background:#FAFCF9}'
       '.famidx h4{margin:0 0 6px;font:700 .8rem/1.2 "Times New Roman",Times,serif;letter-spacing:.14em;text-transform:uppercase;color:#007A3D}'
       '.famidx p{margin:.4em 0;max-width:none}.famidx .fnames{line-height:1.9}.famidx .fnames a{white-space:nowrap;color:inherit;text-decoration-color:#007A3D}'
       '.famidx .fnote{font-size:.85em;font-style:italic;color:#5C574D}'
       '@media(max-width:760px){.famidx{margin:0 0 32px 0;padding:12px 16px}}'
       '@media print{.famidx{break-inside:avoid}}')


def apply(h, chapters=range(1, 13)):
    if MARK in h:
        return h
    pats = _patterns(roster(h))
    counts = {}
    for num in reversed(list(chapters)):
        a = h.find('<div class="erahead" id="ch%d">' % num)
        b = h.find('<div class="erahead" id="ch%d">' % (num + 1))
        if a < 0:
            continue
        if b < 0:
            b = len(h)
        ch = h[a:b]
        spans = _excluded(ch)
        first, ids, k = {}, {}, 0
        out, pos = [], 0
        for m in re.finditer(r'<p(\s[^>]*)?>(.*?)</p>|<div class="note[^"]*">(.*?)(?=<div|</div>)', ch, re.S):
            if any(s <= m.start() < e for s, e in spans):
                continue
            text = _plain(m.group(2) if m.group(2) is not None else m.group(3))
            found = [n for n, rx in pats if n not in first and rx.search(text)]
            if not found:
                continue
            tag = m.group(0)[:m.group(0).find('>') + 1]
            idm = re.search(r'\sid="([^"]+)"', tag)
            if idm:
                pid = idm.group(1)
            else:
                k += 1
                pid = 'fam%d-%d' % (num, k)
                out.append(ch[pos:m.start()] + tag[:-1] + ' id="%s">' % pid)
                pos = m.start() + len(tag)
            for n in found:
                first[n] = (m.start(), pid)
        out.append(ch[pos:])
        ch = ''.join(out)
        items = sorted(((n, first[n][1]) for n in first), key=lambda x: x[0])
        counts[num] = len(items)
        if items:
            box = _box(num, items)
            w = ch.find('<div class="wwsdk">')
            if w >= 0:
                depth, j = 0, w
                for t in re.finditer(r'<div\b|</div>', ch[w:]):
                    depth += 1 if t.group(0) == '<div' else -1
                    if depth == 0:
                        j = w + t.end()
                        break
                ch = ch[:j] + box + ch[j:]
            else:
                ch = ch + box
        h = h[:a] + ch + h[b:]
    apply.counts = counts
    return h.replace('</style>', CSS + '</style>', 1)
