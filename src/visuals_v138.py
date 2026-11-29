# -*- coding: utf-8 -*-
"""v138 (29 Nov 2026, lot 4): visuals for the thin chapters, and one date clash
printed both ways.

David's lot 4: the chapters the audit found thin (2, 3, 5, 6 and 9) each get at
least one chart, table or timeline, chapter 9 gets a map, and photographs from
the photo catalogue go where they fit.

Every number on a figure here is already printed in the chapter's own text, and
each figure's source line carries the same notes as the paragraphs it draws on.
No new facts. The map shows only places chapter 9 names; its coordinates are
those of the book's other maps (src/build_atlas.py, src/build_figs10.py) except
the four noted in fig_ottoman().

Called from build_v5.py right after families_v135.apply(globals()). Every anchor
is asserted, so if the text it hangs on changes the build stops.
"""
import re

import build_atlas as A
import map_style as MS
from build_figs6 import W, RULE, GOLD, T_LAB, T_NOTE, t, wrap, para, svg
from map_style import INK, BODY, NOTE, DOC, DOC_DEEP, CONTEXT

ATT = '#79B491'          # the book's ATTESTED grade (build_v5.GRADE)
TINT0 = '#1A1915'

# Figure titles, for build_v5.FIG_KINDS and tools/restore_svg.KEEP_NEW.
T_CH2 = 'Who wrote the ridge down, 1208–681 BC'
T_CH3 = 'The ridge, measured from Ramallah'
T_CH5 = 'Ghassān after al-Ḥārith, 569–1058'
T_CH6 = 'The hill on paper, 1186–1554'
T_CH9 = 'The schools of 1903, as the Ottoman report counts them'
T_MAP9 = 'The town and its neighbours, 1834–1900'


# ───────────────────────────────────────────── phone-first drawing helpers
def _timeline(head, rows, legend, foot=None):
    """rows: (date, colour, text). A date column, a rule with a dot per row,
    and the text wrapped beside it. 400 units wide, nothing under 14."""
    s = [t(8, 18, head, T_LAB, INK, 'start', '700')]
    y = 30
    for k, (col, lab) in enumerate(legend):
        lx = 8 + k * 196
        s.append(f'<circle cx="{lx+6}" cy="{y+6}" r="5.5" fill="{col}" stroke="#FFFFFF" stroke-width="1.4"/>')
        s.append(t(lx + 17, y + 11, lab, T_NOTE, BODY))
    y += 30
    x_rule, x_txt = 112, 126
    top = y
    for date, col, txt in rows:
        lines = wrap(txt, T_LAB, W - x_txt - 6)
        dl = wrap(date, T_LAB, x_rule - 18)
        s.append(f'<circle cx="{x_rule}" cy="{y+1}" r="6" fill="{col}" stroke="#FFFFFF" stroke-width="1.6"/>')
        for i, ln in enumerate(dl):
            s.append(t(x_rule - 12, y + 6 + i * 18, ln, T_LAB, DOC_DEEP if col != CONTEXT else BODY, 'end', '700'))
        for i, ln in enumerate(lines):
            s.append(t(x_txt, y + 6 + i * 18, ln, T_LAB, BODY))
        y += max(len(lines), len(dl)) * 18 + 12
    s.insert(1, f'<line x1="{x_rule}" y1="{top}" x2="{x_rule}" y2="{y-24}" stroke="{RULE}" stroke-width="2"/>')
    if foot:
        s.append(f'<line x1="8" y1="{y}" x2="{W-8}" y2="{y}" stroke="{RULE}"/>')
        f, y = para(8, y + 20, foot, T_NOTE)
        s.append(f)
    return s, y


def _bars(head, rows, mx, unit_x=130, foot=None):
    """rows: (label, sublabel, value, value text, colour). Horizontal bars."""
    s = [t(8, 18, head, T_LAB, INK, 'start', '700')]
    y = 34
    span = W - unit_x - 58
    for lab, sub, v, vt, col in rows:
        s.append(t(8, y + 13, lab, T_LAB, INK, 'start', '700'))
        if sub:
            s.append(t(8, y + 31, sub, T_NOTE, NOTE, 'start', '400', 'italic'))
        w = max(2, span * v / mx)
        s.append(f'<rect x="{unit_x}" y="{y+1}" width="{w:.1f}" height="16" fill="{col}"/>')
        s.append(t(unit_x + w + 6, y + 14, vt, T_LAB, INK, 'start', '700'))
        y += 44 if sub else 28
    if foot:
        s.append(f'<line x1="8" y1="{y}" x2="{W-8}" y2="{y}" stroke="{RULE}"/>')
        f, y = para(8, y + 20, foot, T_NOTE)
        s.append(f)
    return s, y


# ───────────────────────────────────────────── chapter 2
def fig_ch2():
    rows = [
        ('about 1200–1000 BC', ATT, 'The hill country goes from about 25 settlements to about 250, and to something near 45,000 people.'),
        ('1208 BC', DOC, 'Merneptah’s stele: the first outside witness names Israel, as a people in Canaan.'),
        ('about 1175 BC', ATT, 'The Philistines reach Ashkelon. Within two centuries their DNA signal is gone.'),
        ('about 840 BC', DOC, 'The Mesha Stele: Moab’s own account of its war with Israel. Found at Dhībān in 1868.'),
        ('8th–7th c. BC', ATT, 'The first works of the Sabaean dam at Maʾrib.'),
        ('745–681 BC', DOC, 'From Tiglath-pileser III to Sennacherib, Assyria writes this country down: tribute lists, deportations, Lachish.'),
    ]
    s, y = _timeline('Who wrote the ridge down, and when', rows,
                     [(DOC, 'a document of the time'), (ATT, 'survey, dig or genes')],
                     'In none of these documents is the land ever empty.')
    return svg(y + 4, 'A timeline of the outside witnesses to the ridge, 1208 to 681 BC', ''.join(s))


# ───────────────────────────────────────────── chapter 3
def fig_ch3():
    rows = [('al-Bīra', 'a Crusader church', 1.5, '1.5 km', CONTEXT),
            ('Khirbet et-Tireh', 'churches, oil press', 2, '2 km', DOC),
            ('Bethel', 'garrisoned, AD 69', 4, '4 km', DOC),
            ('Jifnā, Gophna', 'capital of a toparchy', 7, 'about 7 km', DOC),
            ('al-Qubeiba', 'Castellum Emmaus', 9, '9 km', CONTEXT),
            ('Ṭaybeh, Ephraim', 'John 11:54', 11, '11 km', DOC),
            ('Jerusalem', '', 14, '14 km', DOC),
            ('Bethany', '', 15, '15 km', DOC),
            ('Jericho', '', 23, '23 km', DOC)]
    s, y = _bars('Kilometres from the centre of Ramallah', rows, 23, 150,
                 'Every place the Gospels and Josephus name on this ridge lies within a day’s walk of the hill where Ramallah stands. Grey: places the chapter names from later centuries.')
    return svg(y + 4, 'Distances from Ramallah to the places of chapter three, in kilometres', ''.join(s))


# ───────────────────────────────────────────── chapter 5
def fig_ch5():
    rows = [
        ('569', DOC, 'al-Ḥārith ibn Jabala dies, named in Greek writing of his own time.'),
        ('593/4', DOC, 'Evagrius: the Greek sources stop naming the family.'),
        ('636', CONTEXT, 'The conquest. At Pella, Jarash and Amman the towns go on: no destruction, no abandonment.'),
        ('684', DOC, 'Marj Rāhiṭ: the Ghassān are still a people, forty-eight years after the conquest. Syriac records of 684 and 793 name a bishop for Ghassanid Christians, in the Golan.'),
        ('into the 830s', DOC, 'Named Ghassanid men hold office in Damascus.'),
        ('about 890', DOC, 'al-Yaʿqūbī places Ghassān at Gharandal, south of Karak: 321 years after al-Ḥārith, 296 years after the Greek sources fell silent.'),
        ('1058', DOC, 'The church at ʿAbūd, eighteen kilometres from Ramallah, is rebuilt, and the work is dated.'),
    ]
    s, y = _timeline('The record after the kingdom', rows,
                     [(DOC, 'a dated record'), (CONTEXT, 'the setting')],
                     'A people, still named and still placed. Not one father: the line still runs 931 years from 569 to Rāshid with no names.')
    return svg(y + 4, 'A timeline of the records of Ghassān after al-Ḥārith, 569 to 1058', ''.join(s))


# ───────────────────────────────────────────── chapter 6
def fig_ch6():
    rows = [
        ('1186', DOC, 'A charter names “the royal road by which one goes to Ramelie”. Its editor doubted the charter.'),
        ('1279–80', DOC, 'Sultan Qalāwūn’s endowment names Rām Allāh, about 283 years before the founding. The deed was shown to a court in 1565 and is lost.'),
        ('1330', DOC, 'Tankiz’s endowment names the village as the eastern boundary of ʿEin Qīniya.'),
        ('1495', CONTEXT, 'Mujīr al-Dīn’s topography of Jerusalem and Hebron: no Ramallah in it.'),
        ('1525–28', DOC, 'The register finds the land worked and nobody living on it.'),
        ('1531–32', DOC, 'A village again, with a revenue of 500 akçe.'),
        ('1538–39', DOC, 'Four Muslim households, the first people of this place whose names we have.'),
        ('1553–54', DOC, 'Six households.'),
    ]
    s, y = _timeline('The name on paper, the hill counted', rows,
                     [(DOC, 'a document names the place'), (CONTEXT, 'a search that found nothing')])
    y += 4
    s.append(f'<line x1="8" y1="{y}" x2="{W-8}" y2="{y}" stroke="{RULE}"/>')
    s.append(t(8, y + 24, 'Households living on the hill', T_LAB, INK, 'start', '700'))
    y += 34
    for yr, n in (('1525–28', 0), ('1538–39', 4), ('1553–54', 6)):
        s.append(t(8, y + 14, yr, T_LAB, BODY))
        for k in range(n):
            s.append(f'<rect x="{104 + k*26}" y="{y}" width="20" height="18" fill="{DOC}"/>')
        s.append(t(104 + max(n, 0) * 26 + (4 if n else 0), y + 14, 'none' if n == 0 else str(n), T_LAB, INK, 'start', '700'))
        y += 26
    f, y = para(8, y + 14, 'The name is older than the town. The hill was endowment land, with no lord, before our families came up it in 1561–62.', T_NOTE)
    s.append(f)
    return svg(y + 4, 'A timeline of Ramallah in the documents from 1186 to 1554, and its households before 1562', ''.join(s))


# ───────────────────────────────────────────── chapter 9
def fig_ch9():
    rows = [('Orthodox school', 'founded 1776–77', 30, '30 boys', TINT0),
            ('Orthodox school', 'founded 1805–06', 40, '40', TINT0),
            ('Latin boys’ school', 'founded 1858–59', 18, '18', TINT0),
            ('Protestant boys', 'founded 1875–76', 30, '30', TINT0),
            ('The Germans’ two', 'girls’ schools, 1890–91', 82, '82 girls', GOLD)]
    s, y = _bars('Pupils in 1903, school by school', rows, 82, 160,
                 'The schools in the order they were founded. The Ottoman report of 1321 AH (1903) gives each its year and its pupils.')
    return svg(y + 4, 'Pupils in each Ramallah school in 1903, by the Ottoman report', ''.join(s))


# ───────────────────────────────────────────── chapter 9: the map
def fig_ottoman():
    """The district sheet of chapter 6, with only the places chapter 9 names.
    Coordinates are the book's own (build_atlas.fig_district, fig_oldest;
    build_figs10) except Baytūniyā, Abwein and Dayr Ibzīʿ, plotted at their
    village centres (our plotting, to about half a kilometre)."""
    Wp = 860
    s = A._plate(Wp, 0, 'THE TOWN AND ITS NEIGHBOURS, 1834–1900',
                 'The places of this chapter: where the revolt of 1834 was fought and punished, the shaykhs’ seats around a town that had none, and the villages that came to its market.',
                 'Atlas map of Ramallah and the villages named in chapter nine, with terrain')
    M = A.Sheet(*A.fit_box(34.98, 35.42, 31.66, 32.08, 772, 430), 44, 84, 772, 430)
    M.base(s, '10m', terrain={'contour': 100, 'wadi_km2': 6}, key='ottoman9'); M.graticule(s, 0.1, 0.1); M.close(s)
    A.route(s, M, [(31.66, 35.20), (31.78, 35.222), (31.91, 35.222), (31.97, 35.222), (32.08, 35.24)],
            col='#A88452', w=4.4, dash='none')
    rx, ry = M.P(32.065, 35.243)
    A.label(s, rx, ry, 'to Nablus', 9, 0, 'start', 12, '#7A5A2A', '400')
    lx, ly = M.P(31.84, 35.0)
    A.label(s, lx, ly, '← to Jaffa', 4, 0, 'start', 12, '#7A5A2A', '400')
    SITES = [
        # lat, lon, name, note, kind, dx, dy, anchor
        (31.7780, 35.2354, 'Jerusalem', 'Ibrāhīm Pasha re-entered, May 1834', 'doc', 10, 4, 'start'),
        (31.7200, 35.1900, 'Bayt Jālā', '33 killed, 31 May 1834', 'doc', 10, 4, 'start'),
        (31.9603, 35.2158, 'Jifnā', '26 men taken to Egypt', 'doc', 10, -3, 'start'),
        (31.9100, 35.2200, 'al-Bīra', 'Jabal al-Quds', 'sq', 10, 5, 'start'),
        (31.8960, 35.1680, 'Baytūniyā', 'Jabal al-Quds', 'sq', -10, 14, 'end'),
        (32.0200, 35.0800, 'Dayr Ghassāna', 'Banī Zayd', 'sq', 10, 4, 'start'),
        (32.0330, 35.1990, 'Abwein', 'Banī Zayd', 'sq', 10, 4, 'start'),
        (31.9300, 35.1100, 'Rās Karkar', 'Banī Ḥārith', 'sq', -10, 4, 'end'),
        (31.9060, 35.1180, 'Dayr Ibzīʿ', 'Banī Ḥārith', 'sq', -10, 14, 'end'),
        (31.8058, 35.1044, 'Qaryat al-ʿInab', 'Banī Mālik', 'sq', 10, 4, 'start'),
        (31.9720, 35.1900, 'Bīr Zayt', 'its oil the best', 'ctx', -10, 4, 'end'),
        (31.9500, 35.3100, 'et-Ṭayyiba', 'came to sell oil', 'ctx', 10, 10, 'start'),
        (31.9830, 35.3000, 'Kafr Mālik', 'came to sell oil', 'ctx', -10, -6, 'end'),
    ]
    for la, lo, nm, note, k, dx, dy, an in SITES:   # the notes are for the reader of this code; the caption carries them
        x, y = A.mark(s, M, la, lo, k)
        if k == 'sq':   # tell the phone plate (src/phone_maps.py) that the square is a mark
            s[-1] = s[-1].replace('<rect ', '<rect data-mark="seat" ', 1)
        A.label(s, x, y, nm, dx, dy, an, 13, MS.INK if k != 'ctx' else MS.BODY, '700' if k != 'ctx' else '400')
    x, y = A.mark(s, M, 31.9038, 35.2034, 'ram')
    A.label(s, x, y, 'RAMALLAH', 0, -20, 'middle', 13.5, MS.RAMALLAH)
    M.scalebar(s); M.locator(s)
    MS.legend(s, M.y + M.h + 30, [('doc', 'a place of the revolt of 1834'),
                                  ('sq', 'a shaykh’s seat, a throne village'),
                                  ('ctx', 'a village of the oil and the market'),
                                  ('ram', 'Ramallah, on no list of seats'),
                                  ('road', 'the watershed road', '#A88452')], rows=2)
    H = A.foot(s, Wp, M.y + M.h + 74,
               'Ramallah had no shaykhly house and is on no list of throne villages. In 1834 the revolt was punished at the seats around it, and at the Christian village of Jifnā.',
               'Places and what is said of them as in the entries of this chapter: Rood (2006); Robinson and Smith (1841); Macalister and Masterman (1905); Grant (1907); Qassis (2024). '
               'Coastlines after Natural Earth; Lambert conformal conic. Contours every 100 m, the 800 m line bolder. ' + A.TERRAIN_SRC)
    return A.plate_end(s, H)


# ───────────────────────────────────────────── putting them in the book
def apply(g):
    E, c, fig, _plate, RIGHTS = g['E'], g['c'], g['fig'], g['_plate'], g['RIGHTS']
    _add = g['_add_to_entry']

    def title(e):
        return re.sub(r'<[^>]+>', '', e[5])

    def idx(prefix):
        hits = [i for i, e in enumerate(E) if e[0] == 'e' and title(e).startswith(prefix)]
        assert len(hits) == 1, ('visuals_v138: entry', prefix, hits)
        return hits[0]

    # ---------------------------------------------------------------- Part A
    # The founders of Hāthihi Rām Allāh: Shaheen names five, the magazine six.
    i = idx('The Federation')
    old = 'Ṣalāḥ Ṣalāḥ and Shawqī Ghannām. '
    b = E[i][7]
    assert b.count(old) == 1, 'visuals_v138: the founders sentence moved'
    new = (old[:-1] + ' The magazine itself, in 1992 and again in 2011, counts six founders: the sixth is Naʿīm Ḥarb, who left within the year{}. '.format(
        c('<i>Hāthihi Rām Allāh</i>, 1992 vol. 41 no. 1, p. 33, and 2011 vol. 61 no. 6, p. 38, both in the Arabic pages: Naʿīm Ḥarb, one of the six founders of 1952, who left within a year. '
          'As read for the AFRP family research (2026); not yet re-checked against the printed issue. '
          'Naseeb Shaheen, <i>A Pictorial History of Ramallah, Part II</i> (2005), p. 353, names the five above. We print both. From the Harb hand-off.')))
    E[i] = E[i][:7] + (b.replace(old, new),) + E[i][8:]

    # ---------------------------------------------------------------- chapter 2
    _add('The neighbours', fig(fig_ch2(), T_CH2,
        'The dated witnesses of this chapter on one line. Each is told, with its source, in the entries above and below.',
        'Survey counts after Finkelstein (1988), Finkelstein and Silberman (2001) and Killebrew (2005), Israeli authors cited for context{}; '
        'the Merneptah stele{}; Feldman et al. (2019){}; the Mesha Stele{}; the Maʾrib sluices{}; the Assyrian royal inscriptions{}.'.format(
            c('The figures are from the archaeological surveys of the central hill country, summarised by Israeli authors, cited here for context: Israel Finkelstein, <i>The Archaeology of the Israelite Settlement</i> (Jerusalem: Israel Exploration Society, 1988), and revisited in Finkelstein &amp; Neil Asher Silberman, <i>The Bible Unearthed</i> (New York: Free Press, 2001). For the population estimate and the ethnogenesis models, Ann E. Killebrew, <i>Biblical Peoples and Ethnicity</i> (Atlanta: SBL, 2005). <b>These are survey counts, not excavation counts</b>.'),
            c('The Merneptah stele, Cairo Museum JE 31408, from Thebes, year 5 of Merneptah, c. 1208 BC, as in the entry “The highlands fill up”.'),
            c('Feldman et al., <i>Science Advances</i> 5:7 (2019), eaax0061, as in the entry “The neighbours”. The date of about 1175 BC is the usual date for the arrival, not the paper’s own.'),
            c('2 Kings 3:4–27, and the Mesha Stele (the Moabite Stone), Louvre AO 5066, found at Dhībān in 1868.'),
            c('The Maʾrib sluice structures, Sabaean period, c. 8th–7th c. BCE, as in the entry “The great dam of Maʾrib is built”.'),
            c('The Assyrian royal inscriptions of Tiglath-pileser III, Sargon II and Sennacherib; the Lachish reliefs from Sennacherib’s palace at Nineveh, now in the British Museum.'))))

    # ---------------------------------------------------------------- chapter 3
    _add('The roads Jesus used', fig(fig_ch3(), T_CH3,
        'The distances this chapter gives, on one scale.',
        'Distances as measured for this book{}; Khirbet et-Tireh after al-Houdalieh{}; al-Bīra and al-Qubeiba as in this entry{}.'.format(
            c('Distances are great-circle measurements from the centre of present-day Ramallah (31.8996° N, 35.2042° E) to the accepted site of each place. <b>Eṭ-Ṭaybeh measures 10.7 km, printed as eleven.</b> Bethel at four kilometres and Jifnā at about seven are as printed in “Rome returns” and “Rome writes the district down”.'),
            c('Salah al-Houdalieh (al-Quds University), excavations at Khirbet et-Tireh from 2013, two kilometres west of the present town centre, as in “Rome writes the district down”.'),
            c('Pringle, <i>The Churches of the Crusader Kingdom of Jerusalem</i>, s.v. al-Bīra; al-Qubeiba excavated by Bellarmino Bagatti, 1940–44; Franciscan pilgrimage from 1335.'))))

    # ---------------------------------------------------------------- chapter 5
    _add('al-Yaʿqūbī finds Ghassān', fig(fig_ch5(), T_CH5,
        'What the record holds between al-Ḥārith and the silence. The counts of years are this chapter’s own.',
        'Procopius and Evagrius as cited in chapter 4{}; Walmsley{}; Crone, Kennedy and Khalek{}; Michael the Syrian, after Shahîd{}; al-Yaʿqūbī{}; Hamdan Taha at ʿAbūd{}.'.format(
            c('Procopius for al-Ḥārith and his death in 569, as cited in chapter 4. Our count: Evagrius wrote in 593/4; al-Yaʿqūbī wrote about 890. The 931 years run from 569 to Rāshid, about 1500; they are our subtraction.'),
            c('Alan Walmsley, “Pella, Jarash and ʿAmman: Old and New in the Crossing to Arabia, ca. 550–750 C.E.”, as in “The towns do not die”.'),
            c('Crone, <i>Slaves on Horses</i> (1980), 34–36; Kennedy, “Syrian Elites from Byzantium to Islam,” in Haldon (2010), 196–198; Khalek, <i>Damascus after the Muslim Conquest</i> (2011), 43–46, 66–67.'),
            c('Shahîd, BASIC I.2 (1995), p. 893, for the Golan bishopric, as in “al-Yaʿqūbī finds Ghassān in Transjordan”.'),
            c('al-Yaʿqūbī (d. 897), <i>Kitāb al-Buldān</i>: Jibāl, “its town is ʿArandal, and its people are of Ghassān, of Balqayn and others”. Cited in Kennedy (2010), 198.'),
            c('The rebuilding of the church at ʿAbūd, dated 1058; Hamdan Taha’s work at ʿAbūd. See the bibliography, §XXIX.'))))

    # ---------------------------------------------------------------- chapter 6
    _add('The name appears in 1186', fig(fig_ch6(), T_CH6,
        'The documents of this entry in date order, and the households they count.',
        'Strehlke (1869), p. 18, no. 20, with his doubt{}; Ḥammūdeh (2014) and the IRCICA edition of sijill 48{}; Tankiz’s endowment{}; Mujīr al-Dīn{}; Ḥammūdeh (2014), pp. 40–43, for the registers{}.'.format(
            c('Ernst Strehlke, ed., <i>Tabulae Ordinis Theutonici</i> (Berlin, 1869), p. 18, no. 20. Strehlke’s own note says <i>totum hoc diploma spurium videtur</i>, “this whole charter seems spurious.”'),
            c('Ḥammūdeh (2014), p. 40 and n. 17; Jerusalem sijill 48, page 88, printed p. 54 of the IRCICA edition: the deed of 678 AH (1279–80) produced in court in 1565.'),
            c('Tankiz’s endowment of 12 Jumādā I 730 / 3 March 1330, as in this entry.'),
            c('Mujīr al-Dīn al-ʿUlaymī, <i>al-Uns al-jalīl bi-taʾrīkh al-Quds wa-l-Khalīl</i> (1495), searched complete for this project. <b>The silence is weak evidence and is printed as such.</b>'),
            c('Ḥammūdeh (2014), printed pp. 40–43: the registers of 1525–28, 1531–32 (T.D. 131, 500 akçe) and 1538–39 (“only four Muslim families”), and 1553–54 (“six Muslim families resided there”).'))))

    # ---------------------------------------------------------------- chapter 9
    _add('The town gains its churches and schools', fig(fig_ch9(), T_CH9,
        'The five schools the report of 1903 lists, with their founding years and their pupils.',
        'Al-Dabbāgh, <i>Bilādunā Filasṭīn</i> viii/2, p. 247, quoting the Ottoman report{}.'.format(
            c('<span class="ar">مصطفى مراد الدباغ، بلادنا فلسطين</span> viii/2, p. 247, quoting the Ottoman report of 1321/1903; the second school’s date is misprinted there as 1805–1706. <code class="fn">1965_Dabbagh_Biladuna_Filastin_v8_pt2.pdf</code>.'))))

    _add('The peasants’ revolt of 1834', fig(fig_ottoman(), T_MAP9,
        'Every place on this map is named in this chapter. Green: the revolt of 1834, at Jerusalem, at Bayt Jālā, where 33 were killed on 31 May, and at Jifnā, which lost 26 men to Egypt. Squares: the shaykhs’ seats of Banī Zayd (Dayr Ghassāna, Abwein), Banī Ḥārith (Rās Karkar, Dayr Ibzīʿ), Banī Mālik (Qaryat al-ʿInab) and Jabal al-Quds (al-Bīra, Baytūniyā). Grey: villages of the oil and the market. Ramallah had no seat of its own.',
        'Rood (2006), from the Jerusalem court records and the monk Spyridon{}; Robinson and Smith (1841), pp. 78–79{}; Macalister and Masterman (1905), pp. 353–355{}; Grant (1907), p. 260{}; Qassis (2024){}.'.format(
            c('Judith Mendelsohn Rood, “The Time the Peasants Entered Jerusalem,” <i>Jerusalem Quarterly</i> 27 (2006), 28–43: Bayt Jālā attacked the day after Ibrāhīm Pasha re-entered Jerusalem, and 33 killed.'),
            c('Edward Robinson and Eli Smith, <i>Biblical Researches in Palestine</i>, vol. III (1841), pp. 78–79, on Jifnā and the twenty-six men taken to Egypt.'),
            c('R. A. S. Macalister and E. W. G. Masterman, “Occasional Papers on the Modern Inhabitants of Palestine,” <i>PEF Quarterly Statement</i> 37 (1905), pp. 353–355, for the seats of Banī Zayd, Banī Ḥārith, Banī Mālik and Jabal al-Quds.'),
            c('Elihu Grant, <i>The Peasantry of Palestine</i> (Boston, 1907), p. 260, for et-Ṭayyiba and Kafr Mālik at the market.'),
            c('Omar Qassis, “Olive Oil and the Tastes of Palestine,” <i>Jerusalem Quarterly</i> 98 (2024), pp. 16, 21 and 25, for Bīr Zayt among the villages whose oil is best.'))))

    # ---------------------------------------------------------------- photographs
    _add('Rome returns', _plate('period/bethel_general_view_lc.jpg', '../img/period/bethel_general_view_lc.jpg',
        '<span class="made">Photographed 1890–1900.</span> “General view, Bethel, Holy Land.”',
        'Photochrom. Library of Congress, Prints &amp; Photographs Division, LCCN 2002724965, via Wikimedia Commons. ' + RIGHTS['pd'],
        'Photograph'))
    _add('Magna Mahumeria', _plate('loc/01046v_left.jpg', '../img/loc/01046v_left.jpg',
        '<span class="made">Photographed about 1900–1920.</span> “Northern views. Crusader church at El-Bireh.” Cropped to one half of the stereograph.',
        'American Colony Photo Department. Library of Congress, Prints &amp; Photographs Division, Matson Collection, '
        '<a href="https://www.loc.gov/item/2019692543/">loc.gov/item/2019692543</a>. ' + RIGHTS['loc'],
        'Photograph'))
