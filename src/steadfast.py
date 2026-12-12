# -*- coding: utf-8 -*-
"""v105: "Steadfast", the closing pages of chapter 12 for younger readers, with the memorial and the youth-group page.

Text: the Steadfast doc (claude.ai/artifact/1ixp4qPE4BLaBs9fUERtcY, 18 Nov 2026), checked against the book.
Two lines of the doc are left out because no source was found: Budrus's "eight months" and the claim
that Qaddūra camp stood on Cadora land. Names of the dead are printed up to 1967 only; after that, counts.

v140 (12 Dec 2026): every paragraph, name and count now carries a note, read on its page. html(c) is called
from build_v5.py before the notes are numbered, so the notes fall in reading order. Lines no source on the
shelf supports were taken out: the Abū Rayyā centre in the first intifada, the Friends School's land sale
and teaching network, tent schools in the camps, Khalīl Manṣūr among the dead of 1914–18, Rajā Abū
ʿAmāsha (1955), a year for Jamīl Zanāyid Jr., and Al-Haq's count for 1987–90. "Settler car bomb" now says
what the three sources say. "482 homes and buildings" was 482 demolitions (B’Tselem's rows).
"""

SH92 = 'Naseeb Shaheen, <i>A Pictorial History of Ramallah</i> (1992)'
SH05 = 'Naseeb Shaheen, <i>A Pictorial History of Ramallah, Part II</i> (2005)'
NIR = 'Ibrāhīm Nayrūz, <i>Rām Allāh: jughrāfiyā, tārīkh, ḥaḍāra</i> (2004)'
CAD = 'Joseph Jiryes Cadora, <i>Remembering Ramallah</i> (2023), from his 1954 history'
FTB = 'Mogannam and Saah, <i>Ramallah Family Tree Book</i>, v117 (AFRP, 2026)'
GED = 'the AFRP family tree, export of 17 November 2026, the note on the record'
BTS = 'B’Tselem, an Israeli rights group, used here as support only'
PCHR = 'Palestinian Centre for Human Rights, <i>Weekly Report</i>, 28 March – 3 April 2002'
READ = 'read on the page, 12 December 2026'
CH = 'As told in chapter %s, “%s”, with its notes'

ERAS = [
    ('1914–1918: hunger, typhus and the front line', [
        ('Losing', 'The Ottoman army drafted our young men. The army took what it needed, locusts ate the crops, and famine followed; the typhus of 1916 killed, by Shaheen’s count, about three in ten people in the town. For nine months the front ran just north of Ramallah. The family tree names more than a dozen of the men who died, among them Butrous Ibrahim Saah, who was drafted and never came home.',
         CAD + ', printed p. 51: the Ottoman empire “formed committees to expropriate and confiscate all that the army needed,” and the locusts of 1914 (Shaheen has 1915); ' + SH05 + ', p. 34, the chronology: “Typhus plague. About 30% of Ramallah’s population perish”; ' + (CH % ('10', 'The war, the locusts, the typhus')) + ', for the front and the names; ' + READ + '.'),
        ('Caring', 'Dr Philip Maʿlouf died of typhus on 13 February 1916, caught while treating the sick. ʿAzeez and Selma Shaheen said a fig grove kept them alive. In 1918 the Catholic school seems to have served as a hospital.',
         NIR + ', printed p. 300: Dr Philip Maʿlouf died of typhus he caught treating the Turkish soldiers, “13/2/1916”; ' + SH92 + ', p. 162: he “died in the typus epidemic which swept Ramallah in 1916”; ' + SH05 + ', p. 340, the caption of the fig grove; p. 245: “After the British forces entered Ramallah in 1918, the school building … seems to have been used as a hospital”; ' + READ + '.'),
        ('Resisting', 'In 1914 Ḥannā Jiryis al-Nāṭūr, eighteen, and two other Ramallah men were executed by the Ottoman authorities for refusing to join the war. Others hid in the wadis rather than serve.',
         FTB + ', p. 651, record JIR3010: “In 1914, three persons from Ramallah were executed in Jerusalem by the Turks. They were accused of treason for refusing to join the war. Hanna was one of them; he was 18 years old”; ' + NIR + ', printed p. 55, for the men who spent “days and nights in the wilderness and the wadis”; ' + READ + '.'),
    ]),
    ('1936–1939: the great revolt', [
        ('Resisting', 'Ramallah joined the six-month general strike and then the revolt. George Jaber Saah was hanged by the British in the Jerusalem prison on 16 November 1939. Mogannam Mogannam, head of the Arab lawyers, argued the cases of rebel fighters and saved several from the gallows. In 1938 the young men built stone barricades across the streets against the British armoured cars.',
         (CH % ('10', 'The revolt reaches the town')) + ': Ṭūṭaḥ’s diary for the strike; the WAFA register of martyrs and ' + NIR + ', pp. 95–96 and 260–261, for George Saah; ' + FTB + ', p. 144, record SHAR782: he “was credited for arguing multiple cases of Palestinian rebel fighters and getting them saved from the death sentence”; ' + NIR + ', p. 96, for the barricades of 1 October 1938; ' + READ + '.'),
        ('Losing', 'British planes bombed the hills in 1938. Two women and three men were killed by bombs on their way home from the vineyards.',
         'Nancy Parker McDowell, <i>Notes from Ramallah, 1939</i> (2002), pp. 13–17, as in chapter 10, “The revolt reaches the town.”'),
    ]),
    ('1948: the Nakba comes to Ramallah', [
        ('Caring', 'In July 1948 the people of Lydda and Ramle were driven out and walked here in the summer heat. As many as 25,000 refugees, Cadora remembered, reached Ramallah, and the bakers of Ramallah and al-Bīra worked night and day; the four Abū Shahla sisters baked bread for them every day. The Friends Boys School became a hospital, and the Girls School housed about 200 people. Nameh Cadora’s Infant Welfare Society cared for families from Lydda, Ramle and Jaffa. In 1949 the Friends Meeting House held a school for refugee children, and the camps of al-Amʿarī, al-Jalazūn and Qalandiyā were set up. By 1953 two in three people in Ramallah were refugees.',
         CAD + ', printed p. 58: “25,000 refugees who came overnight,” and “the bakers of Ramallah and El-Bireh worked night and day”; printed p. 12, the Infant Welfare Society and “the refugees who fled Lydda, Ramleh, and Jaffa”; ' + NIR + ', printed p. 277, the four Abū Shahla daughters; Christina Jones’s diary, Philadelphia Yearly Meeting, “1948 July”: “The Girls School comes to host some 200 displaced Palestinians, while the Boys School becomes an emergency hospital”; ' + SH05 + ', p. 183, the Meeting House “when refugee school was in session,” 1949; ' + (CH % ('11', 'The catastrophe of 1948')) + ', for the camps and the count of 1953; ' + READ + '.'),
        ('Resisting', 'The town’s own Armed Youth Organisation defended Ramallah, paid for by a tax the people laid on themselves.',
         NIR + ', printed p. 64: to fund the organisation “a special tax was laid on the inhabitants” (<span class="ar" dir="rtl">فرضت ضريبة خاصة على السكان</span>); ' + (CH % ('11', 'The town guards itself')) + '; ' + READ + '.'),
        ('Losing', 'Ḥannā Jiryis ʿUmrān was killed at Muṣrāra in Jerusalem. Ayyūb Rizq Mīkhāʾīl was killed at Nabī Yaʿqūb, where passers-by on the Ramallah road were shot several times in 1947–48 (the tree says 1947; Cadora records deaths there on 18 April 1948, Christina Jones on about 13 and 14 April).',
         FTB + ', p. 400: “He was killed by the Jews in 1948 at the Mousrara Neighborhood in Jerusalem”; ' + (CH % ('11', 'The town guards itself')) + ', for Nabī Yaʿqūb; ' + READ + '.'),
    ]),
    ('1967: the Naksa and the occupation', [
        ('Losing', 'Ramallah fell on 6 June 1967. Dina Kharūfeh, fifteen, and her sister Lucy, twelve, were killed when an air raid hit the Evangelical Home school. They are buried in Ramallah. Anyone who was abroad that September lost the right to live here, and many of our own relatives were among them.',
         NIR + ', printed p. 358: the air raid of “6/6/1967” on the Evangelical Home school, Dina Kharūfeh, fifteen, and Lucy, twelve, “buried in Ramallah”; printed p. 214, those abroad “considered absentees”; ' + READ + '.'),
        ('Caring', 'Ramallah took in the people of ʿImwās, Yālū and Bayt Nūbā, three villages Israel destroyed, and many of them still live here. The Arab Women’s Union fed up to 200 refugee children.',
         NIR + ', printed pp. 31 and 201: the people of ʿImwās, Yālū and Bayt Nūbā came to Ramallah and live in it and its camps; ' + SH05 + ', p. 161: after 1967 the Union gave “a hot noon meal for as many as 200 children of needy refugees”; ' + READ + '.'),
        ('Resisting', 'In 1972 the town elected Karīm Khalaf, and in 1976 it re-elected him with a nationalist council. In 1980 a bomb planted in his car cost him his leg, and town staff, volunteers and the Ramallah First Scouts guarded his hospital room in shifts for more than three months. When Israel dismissed the elected mayors in March 1982, the town boycotted the officer-run town hall. In 1983 Israel made the town take down the Manāra, where the demonstrations gathered. The town rebuilt it in 1999 and 2000.',
         'Who planted the bomb is told three ways: “Israeli terrorists who planted a bomb in his car” (' + SH92 + ', p. 90); “a settler’s booby-trap” (<i>al-Fajr</i>, reprinted in <i>Hāthihi Rām Allāh</i>, March–April 1985, PDF p. 4); men of the occupation’s special forces (Nayrūz, as in chapter 12). ' + NIR + ', printed p. 102, the guard on the hospital “for more than three months”; printed p. 392 n., the boycott of the town hall; ' + SH05 + ', pp. 224–225: the Square was cleared, some say, “to restrict the Square’s being used as a gathering point and lessen the demonstrations”; ' + (CH % ('12', 'Occupation, and the mayor in Houston')) + ', for the elections and the rebuilding; ' + READ + '.'),
    ]),
    ('1987–1993: the first intifada', [
        ('Learning', 'On 10 January 1988 the army closed Birzeit University with a phone call. On 2 February it shut all 800 schools in the West Bank “until further notice.” So teachers taught in secret: Birzeit held classes in the al-Ḥamrā Hotel, the old Bateh house. The Friends School met only about 60 days in 1989–90 instead of 165. When six families on one Ramallah street tried to teach their children together, soldiers came that same afternoon and the classes never began. A pupil carrying a textbook could be taken for questioning.',
         (CH % ('12', 'The first intifada, and the Authority')) + ': Penny Johnson, <i>Journal of Palestine Studies</i> 17:3 and 18:2, for the closures and the six families; the Ramallah Friends School’s history, for the sixty days; Birzeit University’s Right to Education campaign, for the textbook; ' + SH05 + ', p. 100: when the campus was closed “the hotel was one of several sites where as many classes as possible were held”; ' + READ + '.'),
        ('Caring', 'Merchants fed al-Amʿarī camp under curfew. Ramallah people in America raised more than $300,000 for families at home, and from it grew the Sons of Ramallah society.',
         'Lisa Taraki, <i>Journal of Palestine Studies</i> 37:4 (2008), p. 11: the merchants supplied the camp “with food and provisions during the long sieges”; ' + NIR + ', printed p. 315, for the $300,000 and the society; ' + READ + '.'),
        ('Resisting', 'Neighbourhood committees ran daily life. People went on strike, boycotted Israeli goods and refused to pay taxes. Most of it was unarmed.',
         'As in the “What was happening” box of chapter 12, “The first intifada, 1987–1993,” with its note (Al Jazeera, 10 December 2017; Al-Haq, <i>Punishing a Nation</i>, 1988).'),
        ('Remembering', 'At the entrance to Dayr Ghassāna a monument stands for Luʾay of Dār Dāwūd, shot there.',
         'Mourid Barghouti, <i>I Saw Ramallah</i>, pp. 74–75, as in chapter 12, “The first intifada, and the Authority.”'),
    ]),
    ('2000–2005: the second intifada and the siege', [
        ('Losing', 'In its first nine years, 182 people from Ramallah and al-Bīra district were killed, 49 of them children. In April 2002 tanks occupied the town. The hospital morgue filled, and when the curfew lifted for two hours, hundreds of people came out to bury the dead in the hospital yard.',
         'Palestinian Central Bureau of Statistics, <i>Killed in the al-Aqsa Intifada by district, 29 September 2000 – 31 December 2009</i>: Ramallah and al-Bīra, 182, 49 of them under eighteen; ' + NIR + ', printed p. 74: the morgue held twenty-five bodies, and when the curfew lifted for two hours hundreds went to bury the martyrs in the hospital yard (<span class="ar" dir="rtl">بساحة المستشفى</span>); ' + READ + '.'),
        ('Caring', 'Doctors and ambulance crews kept working under fire, and not every patient could be reached. ʿUmar Ḥamāyil of Kafr Mālik bled to death because ambulances could not get to him. Widād Ṣafwān was shot while walking to the hospital.',
         PCHR + ': ʿOmar ʿAbdulhamid Hamayel, 45, of Kafr Mālik, “bled to death since ambulances were not able to reach him”; Widad Hamed Nemer Safwan, 45, of Qaddūra camp, shot by a sniper while “on her way to hospital for emergency medical treatment”; ' + READ + '.'),
    ]),
    ('2002 to today: the Wall', [
        ('Resisting', 'Around Ramallah the Wall runs about 89 km and cuts through 19 villages. In 2004 the International Court of Justice ruled it illegal. From 2005 the people of Bilʿīn marched every Friday to their land, joined by visitors from abroad. In 2007 Israel’s own Supreme Court ordered the route moved, and in 2011 two kilometres came down, returning about 1,200 dunums. Bāsim Abū Raḥma was killed in 2009, and his sister Jawāhir died after breathing tear gas at the march of 31 December 2010. Birzeit’s Right to Education campaign protested the checkpoint on the student road.',
         'ARIJ, <i>Ramallah Governorate Profile</i> (2015), p. 53, for the 89 km and 19 villages; ARIJ/POICA, “The Triumph of Bil’in,” 23 June 2011: the court decision of 4 September 2007, and “the 2 km length electric fence-wall section” taken down so the village “will regain 1200 out of 1968 dunums”; Birzeit University, Right to Education campaign, “History of the Campaign”: in 2002 it organised against “the military checkpoint erected to control the main road between the university and Ramallah”; ' + (CH % ('12', 'The Wall, a capital, and our own people')) + ', for the Court, the marches and the Abū Raḥmas; ' + READ + '.'),
        ('Losing', 'Since 2006 B’Tselem has recorded 482 demolitions in the district for lack of a permit Israel almost never grants. They left 1,064 people homeless, 573 of them children.',
         BTS + ': demolitions database, exported 18 November 2026, Ramallah and al-Bīra district: “482 rows,” “1,064 people left homeless, of whom 573 were minors”; UN-Habitat, <i>Spatial Planning in Area C</i> (2015), p. 18, for the permits; ' + READ + '.'),
    ]),
]
SINCE_2023 = ('Settler attacks on Turmus ʿAyyā, al-Mughayyir, Kafr Mālik and Ṭaybeh rose sharply. In 2025 Ramallah governorate had more attacks than any other, and B’Tselem recorded 88 demolitions there, the most of any year. Villagers stayed on their land and replanted their olive trees.',
              'As in the “What was happening” box of chapter 12, “Since October 2023,” with its notes (OCHA), and of the box “Settlements, 1967 to today” (ARIJ/POICA, the 2025 reports on settler attacks); ' + BTS + ', the demolitions database, 2025: 88; ' + READ + '.')
ADDS_UP = ('The rulers changed every few decades: Ottoman, British, Jordanian, Israeli. What did not change was the answer. A school kept going somewhere, someone fed the stranger, someone refused, and someone wrote down the names. That is the inheritance this book hands on.',
           'Our reading.')

NAMES = [
    ('1914', 'Ḥannā Jiryis al-Nāṭūr, eighteen, executed for refusing to fight, and two men of the town whose names are lost',
     FTB + ', p. 651, record JIR3010.'),
    ('1914–1918', 'Butrous Ibrahim Elias Saah · Ibrahim Daoud El-Karawat · Anton Hanna Omran · Mikhail Saleh Ayoub El-Safadi · Nicola and Elias Ayoub Danfoura · Yousef Hanna Mousa Ahwal · Bajis, Aziz and Mousa Khalil · Khalīl and Niqūlā Ḥishmeh · the infant Nicola Badran · in American uniform, Jameel Abdallah Mikhail and Najeeb Farhat',
     (CH % ('10', 'The war, the locusts, the typhus')) + ' (the tree’s notes, record by record); ' + GED + 's AWD622 and AWD623, Khalīl and Niqūlā Ḥishmeh: “Died in a bomb blast during World War I.”'),
    ('1916', 'Dr Philip Maʿlouf, 13 February, of the typhus he caught treating the sick',
     NIR + ', printed p. 300.'),
    ('1939', 'George Jaber Saah, “George al-Aqraʿ”, hanged in Jerusalem on 16 November',
     'The WAFA register of martyrs, as in chapter 10, “The revolt reaches the town.”'),
    ('1939–1946', 'ʿĪsā Mūsā Khalīl Mūsā and Henry Abū Ḥadīd, in the Second World War · Khalīl Bishāra Mogannam, at the King David Hotel, 1946',
     FTB + ', p. 550, IBR135: “killed in World War II with the US Army”; p. 50, AWD1192: “Died in World War II”; p. 146, SHAR814: “Died young in the bombing of the King David Hotel in Jerusalem in 1946.”'),
    ('1948', 'Ayyūb Rizq Mīkhāʾīl, at Nabī Yaʿqūb, 1947 or April 1948 · Ḥannā Jiryis ʿUmrān, at Muṣrāra',
     FTB + ', p. 400; chapter 11, “The town guards itself.”'),
    ('1967', 'Dina Kharūfeh, fifteen, and her sister Lucy, twelve · Abū al-Ḥabāyib, the newspaper seller',
     NIR + ', printed p. 358, and printed p. 72, quoting Mourid Barghouti: Abū al-Ḥabāyib was found that morning of June 1967, killed by a shell fragment.'),
    ('Year not recorded', 'Jamīl Jamīl Zanāyid Jr., who “was killed by the Zionists,” the tree says',
     GED + ' SHAK1257.'),
]

COUNTS = [
    ('25–27 September 1996', '17', 'WAFA; UN A/52/131'),
    ('29 September 2000 – 2009', '182, 49 of them children', 'PCBS'),
    ('Died in Israeli custody, 1971–2025', '21', 'WAFA'),
    ('2000–2026, all years', '360, 104 of them children', 'B’Tselem (support only)'),
    ('Demolitions recorded, 2006–2026', '482', 'B’Tselem (support only)'),
    ('Left homeless by them', '1,064, 573 of them children', 'B’Tselem (support only)'),
]
COUNTS_NOTE = ('As in chapter 12, “The first intifada, and the Authority” and “The second intifada and the siege,” with their notes, for 1996 (WAFA; United Nations, A/52/131), the PCBS count and the deaths in custody (WAFA). '
               + BTS + ': the fatalities database, exported 17 November 2026, 360 people whose home was in Ramallah and al-Bīra district, 104 of them under eighteen (our count of its rows); the demolitions database, as above; ' + READ + '.')

QUESTIONS = [
    'In 1988 teaching children at home could get a family in trouble. Why would an army be afraid of a classroom?',
    'In 1948 thousands of refugees reached Ramallah in a few days. What would your town need if that happened tomorrow?',
    'Which of the four answers (learning, caring, resisting, remembering) do you see in your own family’s story?',
    'Bilʿīn marched every week for years. What makes a protest last?',
    'Why does it matter to count the homes as well as the people?',
]

TODO = [
    ('Interview an elder.', 'Ask where they were in 1967, in 1988 or in 2002, and what they did. Record it, with their permission, and send it to the Federation, the AFRP.'),
    ('Find your name on the tree.', 'Look for a relative who was born abroad, and work out which war made the family leave.'),
    ('Make a memorial card.', 'Choose one name from the memorial and find out one thing about that person’s life, not only their death.'),
    ('Plant or pick olives.', 'Join a harvest trip in the district, or send support for one.'),
]


def html(c=None):
    """The Steadfast pages. Pass the book's c() so every paragraph carries its note."""
    def n(t, note):
        if not c:
            return t
        return (t[:-1] + c(note) + '.') if t.endswith('.') else t + c(note)

    def era(head, paras):
        return '<div class="sfera"><h4>%s</h4>%s</div>' % (
            head, ''.join('<p><b>%s.</b> %s</p>' % (lab, n(t, note)) for lab, t, note in paras))

    eras = ''.join(era(h, ps) for h, ps in ERAS)
    eras += '<div class="sfera"><h4>Since 2023</h4><p>%s</p></div>' % n(*SINCE_2023)
    eras += '<div class="sfera"><h4>What it adds up to</h4><p>%s</p></div>' % n(*ADDS_UP)
    mem = ''.join('<li><span class="my">%s</span> %s%s</li>' % (y, t, c(note) if c else '') for y, t, note in NAMES)
    tab = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in COUNTS)
    gaps = n('The tree has three men marked only “killed,” with no cause, or no year: Shawki Mikhail Akel (1977), Suleiman Khaleel Awwad and El-Abid Salah, who was killed on Holy Saturday. If your family knows their story, tell us.',
             GED + 's IBR527 (“He was killed in 1977”), AWD225 (“He was killed”) and IBR1225 (“He was killed on Holy Saturday”).')
    return (
        '<section class="steadfast" id="steadfast">'
        '<div class="sfk">For younger readers · the close of chapter 12</div>'
        '<h3>Steadfast</h3>'
        '<p class="sflead">Every generation of Ramallah has lived through a war, an uprising or an occupation. None of them chose it. '
        'What each one did choose was how to answer it. They kept the schools going when schools were shut. They fed the people who arrived with nothing. '
        'They refused, in the street, in court and in the fields. And they wrote down the names. Palestinians call this <i>ṣumūd</i>, steadfastness. '
        'These pages follow the four answers through the century: <b>learning, caring, resisting and remembering.</b></p>'
        + eras +
        '<div class="memorial"><div class="mk">In memory</div><h4>The people we have lost</h4>'
        '<p class="mnote">Named here up to 1967. After that the dead are too many, and too recent, to name in a family book; they are counted below, each count as its source gives it.</p>'
        '<ul class="mlist">' + mem + '</ul>'
        '<table class="mcount"><thead><tr><th>Since 1967</th><th>Killed or lost</th><th>Source</th></tr></thead><tbody>' + tab + '</tbody></table>'
        '<p class="mfoot">' + n('From 2000 to 2009, the Palestinian statistics bureau counts 49 children of Ramallah and al-Bīra district killed; B’Tselem, an Israeli rights group, counts 104 from 2000 to 2026. Since 2006, B’Tselem has recorded 482 demolitions in the district, leaving more than a thousand people without a home.', COUNTS_NOTE) + '</p>'
        '</div>'
        '<div class="sfyouth"><h4>For youth groups</h4>'
        '<p><b>Questions to talk about</b></p><ol>' + ''.join('<li>%s</li>' % q for q in QUESTIONS) + '</ol>'
        '<p><b>Things to do</b></p><ul>' + ''.join('<li><b>%s</b> %s</li>' % d for d in TODO) + '</ul>'
        '<p><b>Help fill the gaps.</b> ' + gaps + '</p>'
        '</div>'
        '<p class="sfsrc">Each paragraph, name and count has its note. Most facts here are also told in the entries of chapters 10 to 12. '
        'The names come from the family tree’s notes, Cadora, Nayrūz and Shaheen; the counts from WAFA, the Palestinian Central Bureau of Statistics and the United Nations. '
        'B’Tselem, an Israeli rights group, is used only to fill and check them, and is marked where it is used.</p>'
        '</section>')


CSS = """
/* v105: Steadfast, the memorial and the youth-group page (src/steadfast.py) */
.steadfast{margin:28px 0 20px;padding:14px 16px 8px;border-top:3px solid #9A6324;background:#FBF8F2}
.steadfast .sfk{font-variant:small-caps;text-transform:lowercase;letter-spacing:.14em;color:#9A6324;font-size:.82rem;margin:0 0 2px}
.steadfast h3{margin:0 0 8px}
.steadfast p{text-indent:0!important}
.steadfast .sflead{font-size:1.02rem}
.steadfast .sfera{margin:12px 0 4px;break-inside:avoid-page}
.steadfast .sfera h4{margin:0 0 4px;color:#007A3D}
.steadfast .sfera p{margin:0 0 6px}
.memorial{margin:18px 0 14px;padding:12px 14px 6px;background:#fff;border:1px solid #D8D0C0;break-inside:avoid-page}
.memorial .mk{font-variant:small-caps;text-transform:lowercase;letter-spacing:.2em;color:#77726A;font-size:.8rem;text-align:center}
.memorial h4{text-align:center;margin:2px 0 6px}
.memorial .mnote{font-size:.84rem;color:#5A564E;text-align:center}
.memorial .mlist{list-style:none;margin:8px 0 12px;padding:0;font-size:.88rem;line-height:1.45}
.memorial .mlist li{margin:0 0 6px;padding-left:76px;text-indent:-76px;border:0;background:none}
.memorial .mlist li::before,.memorial .mlist li::after{content:none!important;display:none}
.memorial .my{display:inline-block;width:72px;text-indent:0;color:#9A6324;font-weight:700}
.memorial .mcount{width:100%;border-collapse:collapse;font-size:.82rem;margin:4px 0 8px}
.memorial .mcount th,.memorial .mcount td{text-align:left;padding:4px 6px 4px 0;border-bottom:1px solid #E6DFD2;vertical-align:top}
.memorial .mcount th{font-weight:700;color:#3A3730}
.memorial .mfoot{font-style:italic;font-size:.88rem;text-align:center;margin:8px 0}
.sfyouth{margin:14px 0 8px;padding:10px 14px 4px;background:#F4EFE6;border-left:3px solid #007A3D;font-size:.9rem;break-inside:avoid-page}
.sfyouth h4{margin:0 0 6px;color:#007A3D}
.sfyouth ol,.sfyouth ul{margin:0 0 8px;padding-left:20px}
.sfyouth li{margin:0 0 4px}
.steadfast .sfsrc{font-size:.8rem;color:#77726A;margin-top:10px}
@media (max-width:520px){.steadfast{padding:12px 11px 6px}.memorial{padding:10px 10px 4px}.memorial .mlist li{padding-left:0;text-indent:0}.memorial .my{display:block;width:auto}}
"""
