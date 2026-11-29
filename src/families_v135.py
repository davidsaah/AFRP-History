# -*- coding: utf-8 -*-
"""v135.1 (29 Nov 2026, lot 3, the families): the clan hand-offs' history notes,
woven into the chapters where they happened.

David: weave each clan's stories into the era chapter where they happened, and give
each chapter a short "Families in this chapter" index (src/family_index.py).
The notes come from section 7 of the twenty-eight findings files of 29 November
(/mnt/project-files/history/family/*/); the working table is
history/editorial/families_v135_notes.csv. Points already added in PR 98 (v135) are
not repeated here.

Each fact below was read again in the shelf text named in its note, except where the
note says it rests on the clan thread's check (Hathihe issues we cannot re-read here).

Called from build_v5.py right after modern.apply(globals()), so it can reach the
entries of both files. Every anchor is asserted: if the text it hangs on changes,
the build stops instead of dropping a paragraph.
"""
import re

SH92 = 'Naseeb Shaheen, <i>A Pictorial History of Ramallah</i> (1992)'
SH05 = 'Naseeb Shaheen, <i>A Pictorial History of Ramallah, Part II</i> (2005)'
SHEN = 'ʿAzīz Shāhīn, <i>Kashf al-niqāb</i> (1982), English text'
SHAR = 'ʿAzīz Shāhīn, <i>Kashf al-niqāb</i> (1982), the Arabic genealogies'
NIR = 'Ibrāhīm Nayrūz, <i>Rām Allāh: jughrāfiyā, tārīkh, ḥaḍāra</i> (2004)'
CAD = 'Joseph Jiryes Cadora, <i>Remembering Ramallah</i> (2023), from his 1954 history'
HAT = '<i>Hāthihi Rām Allāh</i>'
READ = 'read on the page, 29 November 2026'
OCR = 'read in the OCR text of our copy, 29 November 2026'
CLAN = 'As read for the AFRP family research (2026); not yet re-checked against the printed issue'


def apply(g):
    E, c, CITES = g['E'], g['c'], g['CITES']

    def title(e):
        return re.sub(r'<[^>]+>', '', e[5])

    def idx(prefix):
        hits = [i for i, e in enumerate(E) if e[0] == 'e' and title(e).startswith(prefix)]
        assert len(hits) == 1, ('families_v135: entry', prefix, hits)
        return hits[0]

    def _locate(prefix, anchor):
        i = idx(prefix)
        for field in (7, 6):
            s = E[i][field]
            if s.count(anchor) == 1:
                return i, field, s
        raise AssertionError(('families_v135: anchor not found once', prefix, anchor))

    def _put(i, field, s):
        E[i] = E[i][:field] + (s,) + E[i][field + 1:]

    def weave(prefix, anchor, text):
        """Insert text straight after anchor, inside its paragraph."""
        i, f, s = _locate(prefix, anchor)
        k = s.find(anchor) + len(anchor)
        _put(i, f, s[:k] + text + s[k:])

    def weave_end(prefix, anchor, text):
        """Insert text at the end of the paragraph that holds anchor (before its </p>)."""
        i, f, s = _locate(prefix, anchor)
        k = s.find('</p>', s.find(anchor))
        assert k > 0, (prefix, anchor)
        _put(i, f, s[:k] + text + s[k:])

    def para_after(prefix, anchor, text):
        """A new paragraph after the paragraph that holds anchor."""
        i, f, s = _locate(prefix, anchor)
        k = s.find('</p>', s.find(anchor))
        assert k > 0, (prefix, anchor)
        k += 4
        _put(i, f, s[:k] + '<p>' + text + '</p>' + s[k:])

    def para_before(prefix, anchor, text):
        i, f, s = _locate(prefix, anchor)
        k = s.rfind('<p>', 0, s.find(anchor))
        assert k >= 0, (prefix, anchor)
        _put(i, f, s[:k] + '<p>' + text + '</p>' + s[k:])

    def after_note(prefix, anchor, text):
        """Insert text after the note (and full stop) that closes the sentence holding anchor."""
        i, f, s = _locate(prefix, anchor)
        k = s.find('</sup>', s.find(anchor))
        assert k > 0, (prefix, anchor)
        k += len('</sup>')
        if s[k:k + 1] in '.,;':
            k += 1
        _put(i, f, s[:k] + text + s[k:])

    def after_block(prefix, anchor, text, closer='</div>'):
        """A new paragraph after the box (table) whose footer holds anchor."""
        i, f, s = _locate(prefix, anchor)
        k = s.find(closer, s.find(anchor))
        k = s.find(closer, k + len(closer)) + len(closer)
        _put(i, f, s[:k] + '<p>' + text + '</p>' + s[k:])

    def append(prefix, text):
        i = idx(prefix)
        _put(i, 7, E[i][7] + '<p>' + text + '</p>')

    def note_add(prefix, anchor, extra):
        """Add to the note of the first citation after anchor."""
        i, f, s = _locate(prefix, anchor)
        m = re.compile(r'<sup class="cn"><a href="#n(\d+)"').search(s, s.find(anchor))
        assert m, (prefix, anchor)
        n = int(m.group(1))
        CITES[n - 1] = CITES[n - 1] + ' ' + extra

    # ================================================================ chapter 8
    para_after('The five sons and the eight clans', 'It is the record.',
        'The houses inside the clans keep stories of their own, and Shāhīn wrote many of them down beside the family trees. '
        'The Bateh, of the Ibrāhīm clan, descend from Salāmeh, “nicknamed al-Wāwī al-Bāṭeh.” His son Sālem Abū Rās, the family tells, killed a Maghribi attacker with a hoe to save a woman, '
        'and she said that if she had to marry, she would marry the man who had protected her honour. He asked for her hand. '
        'The ʿAqqāl, a branch of the Rayyān, took their name because their grandfather wore the <i>ḥaṭṭa</i> and the <i>ʿiqāl</i>; his wife came from Birzeit. '
        'The Shāmiyeh are named for their founder Khalīl, “and it seems his mother was from al-Shām,” Damascus or Syria, and his son Manṣūr was the grandfather of the Warraʿ and the Ṭazaʿa. '
        'The Ṣalāḥ, the Qandaḥ and the Kammūn go back to one man, Sulaymān son of Shiḥādeh. '
        'Some names are titles. <i>Khūrī</i> means priest, so every clan had its Khourys, and they are not kin through the name. These are family traditions, as the families gave them{}.'.format(c(
            SHAR + ', PDF pp. 709 (Salāmeh al-Wāwī al-Bāṭeh and Sālem Abū Rās), 669 (al-ʿAqqāl), 303 and 307 (Āl Shāmiyeh, Āl Warraʿ wa-l-Ṭazaʿa) and 780 (Āl Ṣalāḥ wa-l-Kammūn), '
            + OCR + '; the OCR is rough and the page images want a reading by eye. ' + SH05 + ', p. 100: “The Bateh family belong to the Ibrahim clan, Dar Ibrahim”; '
            'p. 117: “In Arabic, the word khoury means ‘priest’”; ' + READ + '. From the Bateh, Rayyan, Shamieh, Warra, Kandah, Salah and Khoury hand-offs.')))

    para_after('New families arrive', 'and the Nazzāl from Rafīdiyā in 1855, not about 1805.',
        'Nayrūz agrees with Cadora on the ʿAjlūnīs and tells it as a flight. In 1825, he writes, about eight hundred of the Rabāḍī clan came from ʿAjlūn, '
        'so that the town grew to about two thousand and the newcomers came near to half of it. They were folded into Dār Jaghab and took the Jaghab name, '
        'and among them were the first Greek Catholics of Ramallah. Shāhīn names the first of them, Khalīl ʿAjlouny of al-Rabāḍiyya near ʿAjlūn, of the Banī ʿĪsā, '
        'and says the Jaghab gave him part of their land{}. '
        'Shāhīn also tells how the ʿAraj took root. Ibrāhīm ʿAraj, an old man when he left Dayr Ibān, married Ḥarbiyyeh, a widow of the Ḥarb family, '
        'and every ʿAraj of today descends from their son Ibrāhīm{}.'.format(
            c(NIR + ', printed pp. 181, 198, 206 (note: the Palestinian Encyclopaedia also dates the coming from ʿAjlūn to 1825) and 291, ' + OCR
              + '; ' + SHEN + ', p. 25 (PDF p. 19), ' + READ + '. From the Ajlouny hand-off, which notes that the tree’s five generations from Khalīl fit about 1750 better than 1825.'),
            c(SHEN + ', p. 26 (PDF p. 20): “Ibrahim ʿAraj, an elderly man, married a Ramallah widow named Harbiyyeh, from the Harb family”; ' + READ + '. From the Harb hand-off.')))

    after_note('New families arrive', 'and Peake’s, through ʿAjlūn and Burqīn. We print both by name',
        ' Nayrūz tells a third version, which joins the other two. A wandering shoemaker from Galilee, Khalīl of Safad or Acre, married Ḥishmeh al-Saah of Ramallah in Safad, '
        'about 1795, and they lived at Burqīn. Their five sons came up to Ramallah to their mother’s brothers, the Saah, about 1850, and the town, which did not know their father, '
        'called them the sons of Ḥishmeh. From them came two families, al-Ṣafadī and Ḥishmeh. We print it beside the other two{}.'.format(
            c(NIR + ', printed p. 198, and p. 205, the note that dates the marriage to 1795 and the sons’ coming to 1850, after Abū Rayya, and gives al-Farḥān’s 1865; ' + OCR + '. From the Ayoub and Hishmeh hand-offs.')))

    para_after('The five sons and the eight clans', 'It became the first quarter outside the old village',
        'Others followed him out. In 1912 several Qandaḥ families left their courtyard homes in the old village and built five houses of their own, '
        'where the Greek Orthodox Club now stands, across the street from the government secondary school{}.'.format(
            c(SH05 + ', p. 64, ' + READ + '. From the Kandah hand-off.')))

    weave('Feuds, a pasha and a faction', 'all of Ramallah was Qays except the Shaqara.',
        ' Shāhīn gives the reason. The Shakara’s land and crops lay near Baytūniyā, whose people were Yaman, so to keep them safe the clan declared itself Yaman{}.'.format(
            c(SHEN + ', p. 35 (PDF p. 29), ' + READ + '. From the Zayed hand-off.')))

    note_add('Feuds, a pasha and a faction', 'in the house of ʿĪsā Abū Salāmeh',
        SHEN + ', p. 34 (PDF p. 28), tells the same night and calls the host “Sheik Esa Abu Salamy, head of the Sharaka clan”; ' + READ + ' (the Salameh hand-off).')

    # ================================================================ chapter 9
    weave_end('The town gains its churches and schools', 'Shāhīn has his Ramallah school at work from about 1848 or 1850',
        ' Nayrūz counts it the town’s first true school. It began in Dār Zāyed in the Shaqra quarter, moved to the qāḍī’s house in al-Ḥarja and ended in the Ḥabash house, '
        'and it closed with most of the schools of the district in 1914{}.'.format(
            c(NIR + ', printed p. 358, ' + OCR + '. From the Zayed hand-off.')))

    para_after('The town gains its churches and schools', 'In 1878 the mission schools',
        'Our families kept the proof on paper. Ibrāhīm Dāʾūd Ḥarb carried a letter of July 1879 from the Christian Missionary School in Jerusalem, '
        'testifying that he had mastered English and German, at a time when there was hardly any schooling for boys in Ramallah. '
        'In a deed of 1896, for a field he bought from the priest Ghānim son of the priest ʿAṭallah for 41 French gold francs, he is written down as “the Protestant”{}.'.format(
            c(SH92 + ', pp. 269 and 264 (PDF pp. 271 and 266), ' + READ + '. From the Harb hand-off.')))

    after_note('The town gains its churches and schools', 'Hishmeh, who had been the Joneses’ guide, ran the day schools',
        ' Nayrūz names him Yaʿqūb Ḥishmeh. He had guided Eli and Sybil Jones on their journeys in Palestine, Syria and Lebanon from their arrival on 17 April 1869, '
        'and when the Friends’ mission house was finished in 1883 he and his family were the first to live in it{}.'.format(
            c(NIR + ', printed p. 294, ' + OCR + '. From the Hishmeh hand-off.')))

    para_after('The town gains its churches and schools', 'Lamees Nijm',
        'The first pupils became the first teachers. Martha Ṭūṭaḥ, sister of Khalīl Ṭūṭaḥ, ran one of the Friends’ village day schools from about 1900 to 1910, '
        'and Miriam Shatara, mother of Dr Fuad Shatara, was on the staff of the Girls’ Training Home in the 1890s. '
        'The first Quakers of the town were men of the clans. Shaheen prints four of them about 1925, Mitry Salman Shatara, ʿĪsā Abū Shahla, Sulaymān Ṣalāḥ and ʿAbdallah Ṭūṭaḥ, '
        'Khalīl’s father: “four Ramallah elders who clung to their native tradition,” and “all four were also among the earliest Quakers in Ramallah”{}.'.format(
            c(SH92 + ', pp. 50, 46 and 169 (PDF pp. 52, 48 and 171), ' + READ + '. From the Totah, Shatara and Salah hand-offs.')))

    # ================================================================ chapter 10
    para_after('The first four sail for America', 'That one fact tells much of the story',
        'One early party can still be seen. Seven men sat for a studio photograph in 1903 before they left for the United States: '
        'Elias ʿAbd al-Nūr Ṭūṭaḥ, called Abū Ḥaṭab, ʿAbed Mūsā Rukab, Buṭrus Yūsuf Ṭūṭaḥ, Ḥannā Dʿaibes, Sālem Sāba Shatara, Ṣalība Ḥannā ʿAjlouny and Dāʾūd ʿAbdallah Balāṭ. '
        'Four of them worked a few years in America and came home to die in Ramallah. Buṭrus never reached the United States. He fell ill on the way and died in Monterrey, Mexico, '
        'within three months of leaving, the first Ramallah man to die in the Americas, and “his mother wept and lamented over him for the rest of her life”{}.'.format(
            c(SH92 + ', p. 141 (PDF p. 143), the caption, from the author’s father, who knew all seven; ' + SHEN + ', p. 26 (PDF p. 20); both ' + READ + '. From the Totah and Ajlouny hand-offs.')))

    after_block('Ramallah becomes a city, clan by clan', 'The dates are Nayrūz’s. A qāʾimmaqām',
        'The first governor lived among our families. Aḥmad Murād, the first <i>mudīr</i>, rented the house of ʿAbdallah Khalīl Ṭūṭaḥ when he came in 1902, '
        'and ordered every house whitewashed inside and the streets widened and kept clean. '
        'The years of the shared chair have names too. From 1922 to 1927, Shaheen writes, four men “shared the office of mayor by rotation,” each presiding over the weekly council in turn: '
        'Ibrāhīm ʿAkel, Mūsā Khalīl, Ghannām Sālem Ghannām and Ibrāhīm Salāmeh Ṭūṭaḥ, with Jiryis Ḥannā Buṭrus as secretary. '
        'Cadora names more members of the same council, Jiryis Cadora, Khalīl Ḥarb, Manṣūr Rayyān and Mitri al-Dibāʿī among them, and calls Ṭūṭaḥ “the youngest and most energetic.” We print both lists{}.'.format(
            c(SH92 + ', pp. 24 and 27 (PDF pp. 26 and 29), with the photograph of the four; ' + CAD + ', printed p. 64; both ' + READ + '. From the Totah, Akel and Rayyan hand-offs.')))

    # The Bateh house and the Hamra Hotel (Shaheen 2005, pp. 100-101) is already told in chapter 11.

    after_note('The counting years', 'and ʿAzīz is remembered as the man who wired the town to it',
        ' Each evening another man brought the light. ʿĪsā ʿAudī Sālem Bateh of the Ibrāhīm clan, nicknamed Ṭahmāz because he was short, '
        'climbed the two steps of the cast-iron kiosk at al-Manāra, unlocked it and switched on the street lights{}.'.format(
            c(SH05 + ', p. 224, ' + READ + '. From the Bateh hand-off.')))

    # The Bateh brothers' years of leaving (1910, 1912, 1918) are already in chapter 12's Bateh paragraph.

    weave('The people our town produced', 'Mughannam Elias Mughannam who graduated from the Brooklyn Law School in 1920.”',
        ' In 1930 Aḥmad al-Shuqayrī, later the first chairman of the Palestine Liberation Organisation, trained in his office as a third-year law student, Nayrūz writes, and Mughannam also taught at the Jerusalem law institute{}.'.format(
            c(NIR + ', printed p. 276, ' + OCR + '. From the Mogannam hand-off.')))

    para_after('The people our town produced', 'Into that town came Matiel',
        'Badīʿa’s own family left one of the rare family records of these years. Her father, Ḥannā Jubrān of the Shakara clan (1865–1924), taught in the Orthodox schools of al-Salṭ and Gaza, '
        'was ordained a priest in 1909 and served in Ramle and then, from 1911, at St George in Jaffa. Her mother was Fādiyyeh Ṣalāḥ of the Jaghab. '
        'In his Bible the priest wrote down the birth of each of his eleven children, all but the last by the Julian calendar of the Orthodox Church, and the marriages of four daughters: '
        'Badīʿa married Niqūlā Salāmeh on 30 August 1909, and Martha married Ṣalība ʿAjlouny on 17 January 1910. He is buried behind the Orthodox church of Ramallah{}.'.format(
            c(SH05 + ', pp. 108 and 115–116, ' + READ + '. From the Khoury and Salah hand-offs.')))

    after_note('The war, the locusts', 'died in the uniform of the United States army',
        ' Others served and came home. Būlus ʿĪsā Ṭūṭaḥ, who had gone over about 1908, wore the American uniform in the war, came back a few years after it, married and died in Ramallah. '
        'Our men wore the sultan’s uniform too: Shaheen prints Ḥannā ʿĪsā Shāmiyeh in the uniform of a Turkish soldier{}.'.format(
            c(SH92 + ', p. 161 (PDF p. 163), ' + READ + '. From the Totah and Shamieh hand-offs. The photograph of Ibrāhīm Rashīd Ḥishmeh in the Ottoman army (Shaheen 2005, p. 249) is in this chapter.')))

    weave_end('The revolt reaches the town', 'The Palestinian register of the women martyrs of the revolt names one woman of Ramallah',
        ' Nayrūz remembers a Ramallah woman of that name dying differently, and twice. In one place settlers fired on the early bus from Ramallah to Jaffa in 1936 and killed two Ramallah women, '
        'the mother of Labīb Ḥishmeh and the wife of Mahyūb Khalaf. In another, Farīda al-Shwayrī was killed by Jews, as the wife of Salīm Mūsā Ḥishmeh, Stanley’s interpreter. '
        'They may be one woman; we print the three accounts by name{}.'.format(
            c(NIR + ', printed p. 113 (the note on the Jaffa road) and p. 269, ' + OCR + '. The AFRP tree makes Farīdeh Niqūlā al-Shwayrī the wife of Jiryis Ḥishmeh and the mother of Labīb; the tree is a guide, not a source. From the Hishmeh hand-off.')))

    # ================================================================ chapter 11
    para_before('The town guards itself', 'Nayrūz tells the road war of early 1948',
        'The first of our own to fall in that war were killed on the Ramle road. On a Sunday morning in December 1947 a Ramallah bus was fired on near Baytūniyā. '
        'The driver, Yaʿqūb Khalaf, jumped down and hid in the fields. Three young men were killed: the ticket seller ʿĪsā Salīm Ghanāyim of Ramallah, ʿAbd al-Raḥīm Ṣāliḥ Zaʿtar of al-Bīra and Dāʾūd Yūsuf ʿAbd al-Raḥīm of Bayt Duqqū. '
        'Ramallah and al-Bīra buried them the same day, their coffins wrapped in Arab flags and carried by the scouts and guides of the two towns. '
        'Nayrūz, from the lawyer ʿĪsā Qandaḥ, dates the attack 21 December 1947, which was a Sunday, and names the ticket seller ʿĪsā Ghanāyim, a passenger Muḥammad Zaʿtar, and a young man who worked at the Miami Hotel{}.'.format(
            c(HAT + ', 1987 no. 6, p. 24 (Arabic), «أول شهدائنا», “Our first martyrs”; ' + CLAN + '. ' + NIR + ', printed pp. 113–114, the note on the Jaffa road, ' + OCR
              + '. Cadora’s attack of 14 March 1948 is a different event. From the Ghanayem hand-off.')))

    after_note('Under the Jordanian crown', 'he was minister of transport from 1972 to 1974',
        ' The town sent its lawyers to the parliament too. ʿĪsā Ibrāhīm ʿAkel (1906–1985), who had served in the Mandate attorney general’s office as Crown Counsel, '
        'defended accused men at the trial of 1951 over King ʿAbdallāh’s murder and was elected for Ramallah in 1952; he held the seat until his death. Shaheen gives 1951 in one book and 1954 in the other. '
        'Ḥannā Khalaf died of a heart attack in October 1963, at fifty-nine, while lecturing on Palestine to foreign visitors in the lobby of the Philadelphia Hotel in Amman{}.'.format(
            c(NIR + ', printed p. 272, ' + OCR + '; ' + SH05 + ', pp. 325 and 42, and ' + SH92 + ', p. 175, as given in the Akel and Khalaf hand-offs; p. 42 ' + READ + '.')))

    weave('Under the Jordanian crown', 'that sent Dr Daoud Mikhail to prison.',
        ' The Ramallah members of the parties paid in years. Ṭalʿat Nasīf Ḥarb was arrested on 1 May 1951, Nayrūz writes, and Shaheen counts thirteen years in prison in all before his release in 1965{}.'.format(
            c(NIR + ', printed p. 321; ' + SH05 + ', p. 124; as given in the Harb hand-off, which read both.')))

    para_after('Under the Jordanian crown', 'that sent Dr Daoud Mikhail to prison.',
        'The town gave the Anglican church its first bishop of Ramallah birth. ʿAkel ʿAkel (1920–1975) finished the Friends School in 1939, studied theology in Calcutta, '
        'was made deacon in 1949 and priest in 1950, and served the churches of Amman, Beirut, Irbid and al-Ḥuṣn. He was consecrated assistant bishop in 1974 and died on 20 May 1975, '
        'before he could take up his see. He was a poet, the author of a well-known hymn, and a columnist for <i>Filasṭīn</i> and <i>al-Difāʿ</i>{}.'.format(
            c(NIR + ', printed pp. 271–272, ' + OCR + '; ' + SH05 + ', p. 338, gives about 1971 for the consecration. Shāhīn (1982) calls him Ramallah’s first bishop. From the Akel hand-off.')))

    append('The Federation',
        'The magazine and the Federation were made by a few families. Five students at Wayne State founded <i>Hāthihi Rām Allāh</i> in 1952: Naʿīm Kawwās, Karīm ʿAjlūnī, Farīd Saklallah, Ṣalāḥ Ṣalāḥ and Shawqī Ghannām. '
        'They asked the Ramallah Hospital Foundation in New York for seed money, and five men there, ʿĪsā Bateh, Simon Salāmeh, Khalīl George and Yaʿqūb Kaʿabnī among them, sent $100 by return of post. '
        'At the first convention, on 7 September 1959, the delegates elected the first Executive Committee: Farīd Shatara president, Sālem M. Shunnāra and Shawqī Ghannām vice-presidents, '
        'Karīm F. ʿAjlūnī executive secretary, Naʿīm Kawwās treasurer and David S. Ṣalāḥ assistant secretary. Labīb Ḥishmeh sat on its first board for Cleveland{}.'.format(
            c(SH05 + ', pp. 353–354, ' + READ + '. From the Bateh, Salah, Salameh, Shunnarah, Shatara and Hishmeh hand-offs.')))

    # ================================================================ chapter 12
    weave('Occupation, and the mayor in Houston', 'Born in Ramallah in 1937',
        ' (the Federation’s magazine, at his death, gives 1934{})'.format(
            c(HAT + ', 1985 no. 2, pp. 4–6, reprinting <i>al-Fajr</i>: born 1934, died of heart failure on 30 March 1985, aged 51; ' + CLAN + '. Wikipedia has 1937. From the Khalaf hand-off.')))

    weave('Occupation, and the mayor in Houston', 'From 28 September 1986 an appointed Palestinian council under Khalīl Mūsā Khalīl ran the town until 1996.',
        ' Shaheen dates it 29 September and names its first members: Nabīh Ḥannā Būlus Jaghab, ʿĪsā Būlus Ṭūṭaḥ, Jiryis Ḥannā Shāmī, Aḥmad Shawqī Sayyid and George Ibrāhīm Kashouʿ{}.'.format(
            c(SH92 + ', p. 26 (PDF p. 28), ' + READ + '. From the Totah and Shamieh hand-offs.')))

    after_note('Occupation, and the mayor in Houston', 'Birzeit College was closed by military order for the first time that autumn, after a student march',
        ' The occupation sent teachers away as well. Ilyā Khūrī, who taught mathematics at the Ahliyya school in 1947, became a bishop of the Episcopal church, '
        'and Nayrūz writes that the occupation deported him for resisting it{}.'.format(
            c(NIR + ', printed p. 364, ' + OCR + '; ' + SH05 + ', p. 320, for the Ahliyya faculty of 1947. From the Khoury hand-off.')))

    after_note('The first intifada, and the Authority', 'in May 1999 a Palestinian team performed the first heart catheterisation at the Ramallah government hospital',
        ' Shaheen names the doctor: Niḍāl Ḥarb, a great-grandson of Khūrī Yūsuf Ḥarb, who had studied cardiology at Louisville and opened a heart clinic in the town in late 1998. '
        'The laboratory was paid for by the Ramallah Hospital Foundation in America{}.'.format(
            c(SH05 + ', p. 118, ' + READ + '. From the Harb hand-off.')))

    para_after('The city, counted to the present', 'the family gave the Friends Schools the Shaheen Building (1992)',
        'Other families gave the same way. The Federation’s first scholarship, in 1962, went to Fahed Zarīf Khalaf, who became a doctor at Augusta Victoria Hospital. '
        'Hanna Yaʿqūb (John J.) Sallah of Detroit, who never married, left about $390,000 to the Federation’s Educational Fund, “the largest single donation in its history,” '
        'and it pays for an Arabic language programme in his name. In 1997–99 Alice Jaber and her brothers, Dr Albert and Dr Sam, gave their share of the Abraham Jaber house and land in Ramallah to the same fund{}.'.format(
            c(HAT + ', 1966 no. 6, 1969 no. 6 and 1971 no. 1 (Khalaf); 1999 v48 no. 4, p. 3, and 2000 v49 no. 5, p. 11 (Sallah); 1997 v46 no. 4, pp. 7 and 11, and 1999 v48 no. 4, pp. 3, 8 and 11 (Jaber); '
              + CLAN + '. From the Khalaf, Salah and Jaber hand-offs.')))

    after_note('The city, counted to the present', 'the first woman president of the Federation”',
        ' At home the women’s societies passed from hand to hand. When Matiel Mogannam left the Arab Women’s Union, Ellen ʿAkel, wife of the deputy ʿĪsā ʿAkel, ran it until 1998, '
        'with its home for old women, and then Widad Ṣalāḥ, wife of the pharmacist ʿĪsā Ṣalāḥ{}.'.format(
            c(NIR + ', printed p. 320, ' + OCR + '. From the Akel and Salah hand-offs.')))

    # ---- v137 (29 Nov 2026, lot 3, second batch): from the Shatara, Mogannam and Totah hand-offs.
    # Each read on its page on 29 November 2026. Left out: Khalīl Ṭūṭaḥ's "house taken in 1948"
    # (Hilden, JQ 32, p. 7, says it of Nicola Ziadeh, not Ṭūṭaḥ) and the Ritz Hotel (no page found).
    para_after('The counting years', 'its main transmitter stood in Ramallah</b> until',
        'The radio carried a Ramallah voice of its own. From 1936 to 1943 Wadīʿa Mitrī Shaṭāra was on the Palestine Broadcasting Station twice a week with the Children’s Corner, '
        'often telling Juḥā stories. Born in 1890, she had finished the Girls’ Training Home in 1905 and gone on to the training college in Beirut, the first woman from Ramallah to study there, '
        'and she taught Arabic at the Friends Girls School for more than fifty-five years, until 1964, the year she died{}.'.format(
            c(SH92 + ', p. 242: “She was the first woman from Ramallah to study in Beirut”; “From 1936-43 she was on the Palestine Broadcasting Station twice a week broadcasting the Children’s Corner, a popular program with children, often with many amusing Juha stories”; '
              + HAT + ', September 1964, printed p. 12 (PDF p. 23), for her year in Beirut, 1910–11; ' + READ + '. From the Shatara hand-off.')))

    after_note('The people our town produced', 'trained in his office as a third-year law student',
        ' He headed the syndicate of Arab lawyers in Jerusalem for several terms, and when the National Defence Party was founded at Jaffa on 4 November 1934, under Rāghib al-Nashāshībī, '
        'Mughannam was its secretary{}.'.format(
            c(NIR + ', printed pp. 275–276: <span class="ar" dir="rtl">شغل منصب رئيس نقابة المحامين العرب في القدس لعدة دورات</span>; the party founded at Jaffa “on 4/11/1934,” with Mughannam <span class="ar" dir="rtl">الذي شغل منصب سكرتير الحزب</span>; ' + OCR + '. From the Mogannam hand-off.')))

    para_after('Ramallah becomes a city, clan by clan', 'four lanterns in a few stores',
        'A little of that town still stands. The house of Ghannām Ṭūṭaḥ was photographed as its roof went on in September 1907. When Shaheen wrote, it was a small shop at 1 Liberty Street, behind City Hall and to the west of it{}.'.format(
            c(SH92 + ', p. 36: “Roofing the house of Ghannam Totah (RM 9/1907). This building still stands in Ramallah. Its address is 1 Liberty Street. It is now a small store towards the rear and to the west of City Hall”; ' + READ + '. From the Totah hand-off.')))

    after_note('The people our town produced', 'for the town’s old women',
        ' Shaheen dates that home to 1962, and says it began in rented rooms in the Elias Ṭūṭaḥ building near City Hall, until the Union raised the money for a building of its own{}.'.format(
            c(SH05 + ', p. 158: “As far back as 1962, the Union established a rest home for elderly women … At first space was rented in the Elias Totah building, located near City Hall”; ' + READ + '. From the Totah hand-off.')))
