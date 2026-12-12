# Changelog

## v140.1 — the PDFs, and a "What's new" page (12 Dec 2026)

The three 6×9 PDFs were rebuilt from v140: the main volume (645 pages), the companion (492) and the family edition (247). On every page they match the web book of today; the last PDFs were older than v131. They are not kept in git. Copies are in Drive, Family Tree › BOOK › Roots of Ramallah history, named \_v140. The film link is live on page 2 of the main and family editions.

The book's front page (index.html) has a new page for readers, whats-new.html. It says in plain words what changed since November: one voice, a note on every paragraph, the families, new figures, corrections and the film. The front page also gains cards for that page and for the film. Its counts are updated: 69 figures and 966 notes, not 38 and 267.

## v140 — Steadfast, every line noted (12 Dec 2026)

David: "Do all three" (the PDFs, the Steadfast notes, sharing outward). The "Steadfast" pages that close chapter 12 had no notes. Each of their paragraphs, each line of the memorial, the counts and the "Help fill the gaps" list now carries a note, read on its page: Nayrūz, Cadora, Shaheen (1992 and 2005), the Family Tree Book v117 and John's tree, the PCHR weekly report of 28 March – 3 April 2002, ARIJ/POICA on Bilʿīn, Birzeit's Right to Education campaign, Taraki, the PCBS count and, as support only, B'Tselem's databases. The pages are now put in before the notes are numbered (build_v5.py), so their 31 notes fall in reading order (935 notes before, 966 now).

The 1980 bomb: "a settler car bomb" now reads "a bomb planted in his car", and the note gives the three accounts: "Israeli terrorists" (Shaheen 1992, p. 90), "a settler's booby-trap" (*al-Fajr*, reprinted in *Hāthihi Rām Allāh*, March–April 1985), and the occupation's special forces (Nayrūz).

Taken out, because no source on the shelf supports them:
- the Abū Rayyā centre in the first intifada;
- the Friends School's land sale and teaching network;
- tent schools in the camps;
- Khalīl Manṣūr among the dead of 1914–18;
- Rajā Abū ʿAmāsha (1955);
- 1948 as the year of Jamīl Zanāyid Jr.'s death (the tree gives none; he is now under "year not recorded");
- Al-Haq's count for 1987–90.

Corrected:
- 482 demolitions, not "482 homes and buildings": B'Tselem's 482 are demolition records, 191 of them of homes. This is fixed here and in chapter 12, "The Wall, a capital, and our own people".
- Jawāhir Abū Raḥma: died after the march of 31 December 2010, as in chapter 12.
- The 1918 hospital "seems to have been" the Catholic school, as Shaheen says.

## v139.1 — a link to the movie (30 Nov 2026)

David: "Also add a link to the movie on the family history book." The title page of the web book, and the title verso of the print and family editions, now link to the film on Google Drive (anyone with the link can watch). The link is the fixed Drive file, which each new cut overwrites in place.
## v139 — the merged book checked end to end (30 Nov 2026)

David: "Keep going". After v131–v138 were merged, the web edition and both print volumes were checked end to end:
- All 935 note calls have their note, in order, with working back-links, in the web and print editions.
- No internal link points nowhere in the web edition.
- No `{n}`, `{}` or other placeholder is left in the text.
- No empty paragraph, and no paragraph printed twice.
- The 133 paragraphs that still open with a bold phrase are all deliberate: the box labels, the "What we have found" questions, the method notes and the closing panels.

One fault was found and fixed. The main print volume linked 14 times to the bibliography and the test harness, which are printed only in the companion volume, so the links pointed nowhere. They now say "in the companion volume" (tools/build_print.py).

Left as they are: seven SVG clip ids that occur twice in the web edition, where two drawings of the same map share them. The repeated definitions are identical, so nothing draws wrongly.

## v138 — visuals for the thin chapters, and the Hāthihi founders both ways (29 Nov 2026)

Lot 4. The audit found chapters 2, 3, 5, 6 and 9 thin. Each now has at least one new chart or timeline, chapter 9 has a drawn map, and two photographs from the photo catalogue are added. Every number on a new figure is already printed in its chapter, and each figure's source line carries the same sources as the paragraphs it draws on. No new facts. The code is src/visuals_v138.py.
- Chapter 2, timeline: "Who wrote the ridge down, 1208–681 BC" (the survey counts, Merneptah, the Philistines, Mesha, the Maʾrib dam, Assyria). The survey authors are labelled as Israeli authors cited for context.
- Chapter 3, chart: "The ridge, measured from Ramallah", the nine distances the chapter prints (al-Bīra 1.5 km to Jericho 23 km). Photograph: "General view, Bethel, Holy Land", 1890–1900 (Library of Congress, LCCN 2002724965, from the Drive photo catalogue, HB-per_24), in "Rome returns".
- Chapter 5, timeline: "Ghassān after al-Ḥārith, 569–1058" (569, 593/4, 636, 684, 793, the 830s, about 890, 1058). The catalogue has no picture for this chapter; none is added.
- Chapter 6, timeline: "The hill on paper, 1186–1554", with the households counted on the hill (none, 4, 6). Photograph: the Crusader church at al-Bīra, about 1900–1920 (Library of Congress, Matson, LOC-01046v, never printed before), cropped to one half of the stereograph, in "Magna Mahumeria".
- Chapter 9, chart: "The schools of 1903, as the Ottoman report counts them" (30, 40, 18, 30 and 82 pupils; al-Dabbāgh viii/2, p. 247). Map: "The town and its neighbours, 1834–1900", in the house map style on the chapter 6 district sheet and its terrain (data/terrain/ottoman9.json): the places of the 1834 revolt, the shaykhs' seats and the market villages, all named in the chapter. The phone plate (src/phone_maps.py) now treats a square marked data-mark="seat" as a mark; no other map changes.
- Hāthihi Rām Allāh's founders, printed both ways: Shaheen (2005, p. 353) names five Wayne State students; the magazine itself (1992 v41 no. 1, p. 33, and 2011 v61 no. 6, p. 38, Arabic) counts six, the sixth Naʿīm Ḥarb, who left within the year. The Hathihe pages rest on the clan thread's check.
- Not changed: Salīm Zaʿrūr. The mayors table already prints him 1940–1943, from Nayrūz (2004), p. 387, read again in the OCR; Yūsuf Qaddūra holds 1943–1947 in Nayrūz, Cadora and Shaheen alike. No source we hold gives Zaʿrūr 1943–47, so there is no second date to print.
- Every year and number in chapters 1 to 12 before the change is still there after it (figure numbers aside).
- Report: /mnt/project-files/history/editorial/visuals_v138_report.md.

## v137 — the families, second batch (29 Nov 2026)

David: "Keep going". These are the hand-off notes that v135 and v135.1 left out and that belong in the history. Each was read on its page.
- Chapter 10, the 1930s: Wadīʿa Mitrī Shaṭāra, the first woman from Ramallah to study in Beirut, ran the Children's Corner on the Palestine Broadcasting Station, 1936–43 (Shaheen 1992, p. 242; *Hāthihi Rām Allāh*, September 1964).
- Chapter 10, the professions: Mughannam Ilyās Mughannam headed the Arab lawyers' syndicate in Jerusalem, and was secretary of the National Defence Party, founded at Jaffa on 4 November 1934 (Nayrūz, pp. 275–276).
- Chapter 10, the first council: the house of Ghannām Ṭūṭaḥ, roofed in 1907, still stood at 1 Liberty Street when Shaheen wrote (1992, p. 36).
- Chapter 10, the Women's Union: Shaheen's 1962 for the home for old women, and its first rooms in the Elias Ṭūṭaḥ building (2005, p. 158), printed beside Shāhīn's 1961.
- Left out: the Totah hand-off's "his home was taken over in 1948", which Hilden (*JQ* 32, p. 7) says of Nicola Ziadeh, not Khalīl Ṭūṭaḥ; the Ritz Hotel of 1954, for which no page was found. The 1946 election, the Salāmeh brothers in Manila and the town's firsts were already in the book.

## v135.1 — the families, woven into their chapters (29 Nov 2026)

David approved lot 3, the families: weave each clan's stories into the era chapter where they happened, and give each era chapter a short index of the families in it. This is the second batch, on top of v135 and v136 (Cadora's printed pages). Of the 256 notes in section 7 of the 28 clan hand-offs, 67 were already in the book (v135's eight among them), 29 are added and 23 merged into existing paragraphs or notes, and 137 are held, each with its reason, in /mnt/project-files/history/editorial/families_v135_notes.csv. Every added fact was read on its page, except five Hathihe points, whose notes say they rest on the clan thread's check. The new prose lives in src/families_v135.py.
- Chapter 8: the house names (the Bateh and Salem Abu Ras, the ʿAqqāl, the Shāmiyeh and the Warraʿ and Ṭazaʿa, the Ṣalāḥ, Qandaḥ and Kammūn, and Khūrī as a title); Nayrūz's 1825 flight of 800 Rabāḍī from ʿAjlūn printed beside the 1750 date, and the first Greek Catholics; the ʿAraj and Ḥarbiyyeh; Nayrūz's third Ḥishmeh origin; the five Qandaḥ houses of 1912; the Shakara declaring themselves Yaman.
- Chapter 9: Gobat's school in Dār Zāyed; Ibrāhīm Dāʾūd Ḥarb, "the Protestant" (1879, 1896); Yaʿqūb Ḥishmeh, guide and first resident of the 1883 mission house; Martha Ṭūṭaḥ, Miriam Shatara and the four Quaker elders.
- Chapter 10: the 1903 group of seven and Buṭrus Ṭūṭaḥ's death in Monterrey; Aḥmad Murād's rented house and the 1922–27 rotation, printed with Cadora's list; Ṭahmāz and the street lights; Shuqayrī in Mughannam's office; the priest Ḥannā Jubrān's Bible; Būlus Ṭūṭaḥ and Ḥannā Shāmiyeh in the two uniforms; Nayrūz's two accounts of Farīda's death beside the register.
- Chapter 11: the bus attack of 21 December 1947; ʿĪsā ʿAkel; Ḥannā Khalaf's death in 1963; Ṭalʿat Ḥarb's thirteen years in prison; Bishop ʿAkel ʿAkel; the founders of Hāthihi Rām Allāh and the Federation's first committee.
- Chapter 12: Karīm Khalaf's 1934 beside the 1937; the council of 29 September 1986; Ilyā Khūrī deported; Niḍāl Ḥarb; the first scholarship, the Sallah gift and the Jaber land; Ellen ʿAkel and Widad Ṣalāḥ at the Women's Union.
- Conflicts printed both ways: ʿAjlouny 1750 and 1825; three Ḥishmeh origins; Farīda's death three ways; Karīm Khalaf's birth year; ʿAkel ʿAkel's consecration; the 1922–27 council lists.
- "Families in this chapter" (src/family_index.py): after "What we still don't know" in chapters 7 to 12, the families on the AFRP clan rosters whose names appear in the chapter's text, each linked to its first paragraph. Computed from the built page; figures, captions, the roster table and the closing boxes are not scanned; given names, the two authorities (Cadora, Shāhīn) and men of other towns are left out. Counts: ch7 4, ch8 22, ch9 17, ch10 39, ch11 23, ch12 21. The family edition carries the box with the families whose first place is in its story.
- Every year and number in chapters 1 to 12 before the change is still there after it.
- Report: /mnt/project-files/history/editorial/families_v135_report.md.

## v136 — Cadora's pages are the printed pages (29 Nov 2026)

David: "Yes" (re-pin every Cadora page). The book cited Cadora, *Remembering Ramallah* (2023), by the PDF page of the shelf copy. Wherever a note quotes him, the quotation was on the cited PDF page. That PDF scans printed pp. 48–49 twice (PDF 48–51) and pp. 62–63 twice (PDF 64–67). The printed page is the PDF page up to p. 49, two less from PDF 52 to 65, and four less from PDF 68 on; the page headers (PDF 60 = p. 58, PDF 93 = p. 89, PDF 125 = p. 121, PDF 160 = p. 156) confirm it. 61 page references (in the book and the Questions page) now give the printed page, and one more was corrected outright: the New York Young Men's Association of 1914 is on p. 76, not p. 81 (PDF 80). Left alone: pages up to 49 (the same either way), the Arabic edition of 1954, Cadora as cited by Shāhīn, al-Dabbāgh or Nayrūz, and the one note that already gave a printed page (p. 110, for 1561).

## v135 — the families, first batch (29 Nov 2026)

David: "Keep going" (plan lot 3, the families). The 30 family hand-offs of 29 November (AI-Memory) hold 581 history notes. Most are about the tree or the diaspora clubs, and many are already in the book. This first batch adds the ones that change the history, each read again on its page:
- 1844: the two men killed at Bayt ʿŪr, named (Shaheen 2005, p. 94), and Sulaymān ʿAjlouny, "killed and burned" at Baytūniyā (Shāhīn 1982).
- The divorce of 1837 and the Khalaf land deed of 1844, the oldest family papers Shaheen found (1992, pp. 253–256).
- The first Latin Mass, said in the old Rayyān house; the first baptism, 26 July 1857 (Shaheen 2005, p. 31).
- The first council's kerosene lamps and "four lanterns" (Cadora).
- The Nahda's founder, Badīʿa Khūrī Salāmeh, and her Wednesday embroidery circle (Shaheen 2005, p. 107).
- The Shannon air crash of 15 April 1948: Jacob Ziadeh Farḥāt and Yaʿqūb Shunnāra (*Hāthihi Rām Allāh*, 2024).
- Dr Shawkī Ḥarb and the first open-heart operation, 24 January 1987, after twelve years of refusals (Shaheen 2005, p. 117).
- The Ramzi Jaber house, sealed and blown up in 1987 (*Hāthihi Rām Allāh*, July–August 1987).

## v134 — chapters 1 to 6, every paragraph noted (29 Nov 2026)

David approved the pass. Chapters 1 to 6 (the land, the Iron Age, Rome, Ghassān and Byzantium, early Islam, the Crusaders and Mamluks) now carry a note on every story paragraph, with its source and page, or URL and date read, or a plain "Our reading" where the sentence is ours. Notes were checked against the shelf texts where we hold them; the rest say they rest on an earlier report. The voice pass follows the chapter 12 and chapter 9/7 method: bold-label add-ons folded into the story, duplicates merged, no facts dropped. Chapters 7 to 12 and the "What was happening" boxes are not touched.
- Story paragraphs without a note, before and after: chapter 1, 23 to 0; chapter 2, 11 to 0; chapter 3, 13 to 0; chapter 4, 44 to 0; chapter 5, 23 to 0; chapter 6, 52 to 4 (the four lines of the "What was happening" box, left to the box-notes branch).
- Story paragraphs opening with a bold label, before and after: 4 to 2, 2 to 1, 4 to 1, 23 to 2, 6 to 3, 18 to 3 (what remains are stressed opening sentences of the story, not labels, and, in chapter 6, the three lines of the "What was happening" box).
- Duplicates merged: the Ḥātim al-Ṭāʾī story is told once, in chapter 4, and chapter 5 points to it; the two chart paragraphs of chapter 1 are one.
- Softened: Ṭaybeh is "often described as" the last entirely Christian town; "Nobody rebuilt this landscape" (chapter 3) is replaced by the luminescence dating of standing terraces; "Nobody can date the terraces" is now "nobody has yet dated a terrace wall around our town"; the Syriac numbers of 778–9 are labelled as resting on an earlier report.
- Chapter 6, the Schick box, checked against Pringle I (1993), pp. 287, 293 and 295: the bishop of Karak is "said to have lived in the ninth century" (was "about 800"); the Latin cathedral is "from 1167 or 1168" (Pringle gives 1168); the bishop of 1217 is the Greek bishop at Karak whom Thietmar met; the church of St George of 1329 is the Armenian church given a Bible by Leo IV; Shawbak in 1596 is five Christian households beside sixty-five Muslim (the jizya wording was unsourced).
- Chapter 6: "thirteen kilometres" from Jerusalem is now "fourteen", the distance measured in chapter 3.
- Israeli authors cited in these chapters are labelled in their notes as cited for context.
- Report: /mnt/project-files/history/editorial/ch1_6_notes_v133_report.md.
## v133 — a note on every box paragraph (29 Nov 2026)

David: "Always want citation and fact checking on every point." The seven "What was happening" boxes from the Crusaders to Jordanian rule now carry a note on each of their three paragraphs, as chapter 12's do (v128): the UN's study *The Origins and Evolution of the Palestine Problem* (partition's 56 per cent to 32 per cent of the population; the measures of 1936–39), Rashid Khalidi (perhaps 5,000 killed in the revolt), Masalha, Pringle, Ḥammūdeh, Shaheen, Cadora, Nayrūz, Lauren Banko, Keesing's and *Time*, each read on its page. Lines no source supports are reworded: Britain's army "took Jerusalem" (not "invaded from Egypt"); "locusts spared no crop and hunger followed" (no "requisitions"); planes "came from Sarafand" (not "bombed"); "about half" the Palestinian population (Shaheen's "one-half"); "the town marched" against the Baghdad Pact (no source says students); the WWII uniforms named as the sources name them.

## v132 — chapter 10 in one voice (29 Nov 2026)

Chapter 10, "Emigration and the Mandate": the 43 bold-labelled add-on paragraphs now open as part of the story ("Their money rebuilt the town.", "Some did not come home.", "Behind the fifth candidate lay a quarrel."), with every fact and note kept. The 1932 conference of Orthodox Arab priests at Ramallah was printed twice, from two research rounds; it is now one paragraph, with both notes. The twelve "What was happening" box paragraphs keep their labels, as in chapter 12.

## v130 — chapters 9 and 7 in one voice (29 Nov 2026)

Chapter 9 (the Ottoman town) and chapter 7 (Karak and the road) are retold in one voice by the chapter 12 method. No facts were dropped. Every story paragraph now carries a note with its source and page, and the notes were checked against the shelf texts where we hold them. Nothing in chapters 8, 10, 11 or 12 changed except note numbers.
- Chapter 9: 74 paragraphs before and 76 after. Paragraphs opening with a bold label went from 30 to 4: one is a name (Dr Maʿlouf) and three are "What we have found" answers. Paragraphs without a note went from 26 to 7: the epigraph, the bibliography line, the answers and the gaps. The add-on paragraphs of the revolt, church, schools, twin town, "How the town lived" and "The first doctors" are folded into their entries in date order. The Maḥaṭṭ al-madāfiʿ paragraph moved from src/modern.py into the revolt entry. Shāhīn notes now give printed English pages: the bride-price is at pp. 47–48 and 48–49, not 41–43, and the midwife is at p. 47, not p. 41. Gobat is printed as back in Jerusalem in 1846, with his Ramallah school at work from about 1848 or 1850 (Shāhīn), which keeps both dates. Removed as unsourced: "on the site of the first church of 1807". Cadora says the first church stood until 1951/52.
- Chapter 7: 123 paragraphs before and 106 after. Bold labels went from 57 to 8: the three "What was happening" lines and five answers. Paragraphs without a note went from 70 to 9. The add-ons for "What the family remembers", "Karak was a Christian town", "Musil asked them himself", the Christian settlement, the registers, "When the Ḥaddādīn name enters the record" and "Two false leads" are folded into their entries. Duplicates merged:
  - Cadora's account and "Cadora remembers the land";
  - al-Maʿlūf's Adhraʿ line (now told once, in "When the Ḥaddādīn name enters the record");
  - the stages of the move to Maʿīn.
  The dated items in "When the Ḥaddādīn name enters the record" now run in date order (1806, 1812, 1867, 1879, 1905, the 1920s, 1934, 1979). Two correction boxes in "Who was Rāshid’s father?" are now plain paragraphs. The Ottoman "What was happening" box now carries notes.
- No year or number present before is missing after, in either chapter.
- Report: /mnt/project-files/history/editorial/ch9_7_voice_v130_report.md.

## v128 — chapter 12 in one voice (29 Nov 2026)

David approved the pass. Chapter 12 ("1967 to now") is retold as one continuous story in one voice, with no facts dropped, and every paragraph now carries a note with its source and page (or URL and date read).
- The bold-label add-on paragraphs of v72 to v127 are folded into the running story in date order, with joining sentences; outside the "What was happening" boxes, the "What we have found" answers and Steadfast, no paragraph opens with a bold label. Story paragraphs (epigraph to the end of "Shāhīn closes the record"): 94 before and 92 after; with a bold label, 85 before and 36 after (all of them box paragraphs); without a note, 38 before and 2 after (the chapter epigraph and the April 2002 testimony).
- "The city, counted to the present" now holds the counts, the capital, faith, fields, emigration, schools, women and al-Manāra, each with its own note. The mayors, the councils since 2005, the Christian-mayor decree, the Wall, the cabinet of 2007 and the raids moved to their place in time in the four modern entries. "Shāhīn closes the record" folds its two notes into prose.
- The "What was happening" boxes now carry notes. Facts corrected against their sources: the Khalaf bomb is a car bomb (Nayrūz pp. 100–101 does not call it a settler bomb); Kuwait, about 350,000 Palestinians and nearly four in five gone (HRW 1992); at least 4,973 killed in the second intifada (Al Jazeera 2020); Bilʿīn, 1,968 dunums (POICA 2011); the Gulf War curfew "the most extensive since 1973, if not 1967" (MEW, 27 Jan 1991); "five-star prison" is Taraki p. 9. Dates that conflict are printed both ways by name: the Birzeit closure (8 January 1988, Birzeit University; 10 January, Johnson), the December 1991 curfew (2 December, the magazine; 1 December, IPS), the residency freeze (2000, HRW; 2002, Al-Haq), the Manāra rebuilt (1999, Shaheen; July 2000, Shibli).
- Removed as unsourced: the Muqāṭaʿa as a 1930s Tegart fort and then Jordanian and Israeli headquarters (now "built by the British as a fortress in the 1940s", Jaber), and Arafat's office "from 1996" and home "from the end of 2001" (now Taraki p. 9 and Nayrūz p. 27 n. 30). The 2002 curfew sentence in the city entry and the second "We have found no list" box were duplicates and are merged.
- The chapter epigraph is now attributed to Adania Shibli, *Jerusalem Quarterly* 26.
- Report: /mnt/project-files/history/editorial/ch12_voice_v128_report.md.
## v129 — chapter 8 in one voice (29 Nov 2026)

David: "Keep going" (the one-voice and citations plan, lot 1 and 2, one chapter at a time; chapter 12 is v128). Chapter 8, "The founding families": the sixteen bold-labelled add-on paragraphs now open as part of the story ("A decade before that feud, the town had sheltered a fugitive from Jerusalem…"), with every fact and note kept. The clan names gain their note (Shāhīn 1982, English text, p. 22, read on the page: the Sharaka "lived in the eastern (shark) part"; the Jaghab ox). One line no source supports ("a community that still organises its conventions in Detroit by these names") is softened to what can be said.
## v131 — chapter 11 in one voice (29 Nov 2026)

David: "What's next on the history" (this thread takes chapters 11 and 10; 12 is v128, 8 is v129, 9 and 7 are v130). Chapter 11, "1948 and after": the sixteen bold-labelled add-on paragraphs now open as part of the story ("Then came the march.", "The town took them in.", "On the site the work fell to ʿAzīz Shāhīn…"), with every fact and note kept. The "What was happening" boxes keep their three labels, as in chapter 12; their notes follow once v128's box-note mechanism is merged.

## v127.1 — more gaps filled from the shelf (28 Nov 2026)

David: "Do what you can do from here", and "Always want citation and fact checking on every point". Built on v127; nothing here repeats it. Every quotation was read on the source page (shelf text, magazine page or fetched web page) before it went in.
- "The parish proves itself in writing": the district of Jerusalem in the 1600s, and Aḥmad Ṭurabāy and Muḥammad Farrukh plundering "several villages in the region of Ramallah" (Zeʾevi 1996, pp. 11, 26, 50, 150).
- "How the town lived": Robinson's visit of 5 May 1838 — 200 taxable men, "eight or nine hundred souls", "thrift and wealth", and what the village paid (1841, ii. 133–134; read in the 1856 ed., i. 453–454).
- "The revolt reaches the town": Farīda Ḥishma of Ramallah, killed in Jerusalem in 1937 (WAFA martyrs' registers; both dates printed).
- "The first intifada, and the Authority": residency and family unification, 1967–2002 (Al-Haq 2005, pp. 203–206).
- "The Wall, a capital, and our own people": the mayor's "difficult but manageable" (July 2007) and the 2008 street-naming project; Qalandiyā from sandbags (2001) to terminal (2006), and Kafr ʿAqab behind the Wall (Hammami, JQ 41; OCHA 2014); the names of Muḥammad al-ʿAraj (2014) and Muḥammad Isḥāq Ḥāmid (2021); the raids of December 2023, May 2024 and 26 August 2025 (Mondoweiss); Taraki's "enclave city".

## v127 — one family, three surnames; the council of 1947 (28 Nov 2026)

David: "Do what you can do from here". "Shāhīn closes the record" gains a note on why the Shaheens, Mansours and Muhawiehs are one Sharaka family, in Naseeb Shaheen's own words (1992, p. 176), with the family tree's count of 129 in the male line (64 Muhawieh, 38 Shaheen, 25 Mansour). "The town votes by clan" gains the council's session of 13 November 1947, with Khalīl Ṣalāḥ in the chair and Yūsuf Qaddūra as vice-president (Palestinian Museum Digital Archive 0368.02.0023), also added to the bibliography (Section XXXI C).
"The city, counted to the present" gains two paragraphs since Oslo: the councils of 2005, 2012 and 2022 (The National 2012; CIDOB), and the Wall at Qalandiyā in 2003 (UN OCHA), Fayyāḍ's cabinet sworn in at the Muqāṭaʿa in 2007 (Al Jazeera) and the raid of 4 March 2024 that killed Muṣṭafā Abū Shalbak (Reuters in Arab News).

## v126.1 — al-Samūʿ in the town (28 Nov 2026)

David: "Look". v126 had added its Suez and Samūʿ paragraphs a second time to "Under the Jordanian crown"; they are now merged into the existing ones, with one "What we still don't know" box. Ramallah in November 1966 is now told from Keesing's (p. 21819) and Time (2 Dec 1966): the five-hour battle and curfew of 23–24 November, the Legion firing over the crowd on 25 November, al-Jalazūn under curfew for six days, King Ḥusayn's eight dead.

## v126 — August 1929, al-Buraq (28 Nov 2026)

David: "Dig into it find the citations and add to the book". Chapter 10 has a new entry, "The Buraq Uprising, and a shoemaker": the march of 15 August, the official toll for 23–29 August (Winder, JPS 2012, p. 6), the Shaw Commission's findings (Cmd. 3530, paras 44–45), and the three men hanged (Winder, p. 17). It also gives Ramallah's own memory of 1929, the shoemaker Abū Ibrāhīm saved by Khūrī Yūsuf Ḥarb (Nayrūz 2004, pp. 303–304); placing that in August is labelled as inference. The "What we still don't know" box moves from the earthquake entry to the new one. The bibliography adds Winder 2012 and the Shaw report (Section XXXI C).

v126 also takes in the shelf search of 28 Nov 2026 (David chose "All five"): seventeen new paragraphs, each from the source page.
- Women: brides, widows and the bride-price; midwives and the old women's medicine ("How the town lived"); how the Nahda and the Women's Union began, with 1924/1925 and 1939/1942 printed both ways; Cairo 1944, the Girl Guides' band, the thumbprint receipts of 1939, Dār al-Muʿallimāt 1952 ("The people our town produced"); Yasmin Zahran, Leila Saba Hanna and Janet Michael ("The city, counted").
- Home economy: the market street about 1901–04 and the middlemen; the first council and the farmers; the remittances (1923, the two million dinars); the fields let go.
- 1600–1800: the first to leave (the Ḥassān line at ʿIsfiyā, the Kasābra of al-Mujaydal), labelled as family tradition.
- Events: Suez 1956, Samūʿ 1966 ("Under the Jordanian crown"); the first intifada day by day (Al-Haq 1988, the magazine); when the town became majority Muslim (1967 57.4%, 1997 32%; the 1970s crossing is labelled inference).
- The Orthodox clergy: the 1932 Conference of Orthodox Arab Priests in Ramallah (Khūrī 2022), how the parish chose its priests, Samʿān Dāwūd and the Arab Orthodox Committee, and the cousin-marriage conversions.

## v125.1 — the hospital lease (28 Nov 2026)

The 1961 lease of the Ramallah hospital to the government was negotiated by Samʿān Dāwūd, not ʿAzīz Shāhīn (*Hāthihi Rām Allāh*, January 1962, p. 32).

## v125 — the Bateh family (28 Nov 2026)

David chose "All seven" (add the Bateh material). From Naseeb Shaheen, *A Pictorial History of Ramallah II* (2005), pp. 100–105, *Hāthihi Rām Allāh* (July 1972, p. 4; June–July 1973, p. 9) and the family tree:
- Chapter 10, the 1927 earthquake: ʿAbdallah ʿĪsā Bateh's house in Dār Ibrāhīm, left unfit to live in; the family rebuilt on Radio Street.
- "The people our town produced": the Ramallah Trading Company (bought from Ibrāhīm Sālem and Yūsuf Dirbās in April 1916; 85 Washington Street; supplier to the peddlers; still trading, its hundredth year marked in 2016) and the "Uncle Easa" funeral quote of 1973.
- "The diaspora builds a hospital": the magazine's 1919 "original Ramallah Foundation" of ʿĪsā Bateh and ʿAzīz Shāhīn, printed beside the Foundation's own 1943 (both dates kept); the Hamra Hotel's century, home 1932, hotel 1942, Birzeit classrooms in the first intifada, women's dormitory.
- "The city, counted to the present": the family that left entirely; about nine in ten Bateh weddings with a recorded place were in Ramallah; Yaʿqūb Ḥanna Bateh, the last in the town, died about 1965.
- Four Shaheen plates: the family about 1925 (p. 102), father and son 1931–32 (p. 103), the wedding of 23 June 1946 (p. 105), a reception at the Hamra about 1955 (p. 300).

v125 also takes in the Shaheen family (David chose "All six"), from Naseeb Shaheen 1992 pp. 140–41 and 2005, Shāhīn's preface, *Hāthihi Rām Allāh* 1959–2012 and the carpet trade press:
- "The first four sail for America": ʿAzīz Shāhīn's 1911 journey (London, refused at Liverpool for trachoma, Rotterdam, Veracruz, robbed at the border, $40 from Chicago).
- "The people our town produced": Wabash Avenue 1916 (Cadora: 1913), Katherine Rug Mills in Dalton (1942 or 1944–46), World Carpets 1954, Mohawk 1998.
- "The diaspora builds a hospital": ʿAzīz as the man on the site from 1958, and "Two families, one cause" (bedspreads in the First World War, 1968 relief and Knoxville honours, the 1939 Salamy–Bateh marriage).
- June 1967: the Federation's relief through ʿAzīz, about $24,000 in 1967–68.
- "The city, counted to the present": the girls' school, the 1966–2017 trust, the Birzeit and Friends Schools buildings.
- "Shāhīn closes the record": how the 1982 book was made, and his death on 10 January 1996 aged 101 (103/104 elsewhere).

## v124 — Ramallah's ministers, checked (26 Nov 2026)

"Under the Jordanian crown": the ministers passage now adds Simʿān Dāwūd (twelve governments, 1955–69) and Nadīm al-Zarw (named in April 1970 and stood down the same day; transport 1972–74), and notes the dispute over which Jalīl Badrān was minister in December 1955. Every post and date was checked against the Prime Ministry of Jordan's ministers database (pm.gov.jo). The al-Madīna print page of 16 March 2009 has been added to the shelf.

## v123 — the Jerusalem Quarterly and JPS findings (26 Nov 2026)

David: "yes" (write the new findings in). From the JQ and JPS articles shelved on 26 Nov:
- The Rafeedie family: a second, independent witness to the Rafīdiyā origin. Abdel Jawad (JQ 36, p. 29, n. 48; oral, interview with Zahwa al-Rafidi, 1995) says the family came after a blood feud and settled in al-Bīra "after they had been rejected by Christian Ramallah". Printed with his "probably".
- The al-Rafidi story (David: "put in the rafidi story"): Ibrahim Hanna al-Rafidi, al-Bīra's scribe (a 1901 land sale in his hand), who ran the town after the British deported its two leaders, respected by its Muslims, died without heirs (JQ 36, pp. 28–29).
- 1948: Munayyer's "Fall of Lydda" now read and cited directly (JPS 27:4, p. 82): Ramallah stoned and cursed the Arab Legion. Mildred White and Donn Hutchison (JQ 80, pp. 92–93): refugee families in the Friends Meeting House and tents on the Girls School grounds.
- Emigration: Katrina Saʿāde's story from the Saʿāde–Farḥāt letters (Bawalsa, JQ 47, pp. 11, 18); the Dayr Dibwān figures, farming 78% → 12% and abroad 6% → 61%, 1950s–1981 (Escribano and El-Joubeh, JPS 11:1, pp. 151–52).
- The Orthodox struggle, 1908–09 (David: "yes"): the lay demands, the Synod's suspension of Damianos on 13 December 1908, the rising (six killed, churches occupied) and his return in February 1909; the laity "unable to change the balance of power" (Papastathis and Kark, JQ 56–57). Goodgame (JQ 89, p. 41): Ramallah's laity has little contact with the Greek Brotherhood today.
- Olive oil: Ramallah's district second only to the north in oil; the villages named for good oil; old people sending new-press oil "to the soap factories in Nablus" (Qassis, JQ 98, pp. 16, 21, 25).

## v122 — Seetzen's page, Musil filed (26 Nov 2026)

Seetzen (1854) vol. I p. 411 read: on 24 March 1806 Greek Christians from Karak camped at Ḥumaymāt "call themselves Ḥaddādīn"; the earliest eyewitness record of the name, and not "Bedouin" as Chatelard has it. P. 416 lists the ruin Haddâde in the land of Karak, corroborating Musil's ḫ. el-Ḥaddâde. Musil III now cited from the shelf copy. Al-Ṭīra DOI added; stale gap notes cleared.

Also (v122b): Ḥumaymāt placed just inside Karak's farmland by Musil III p. 88 (the northern boundary "from Khirbet Fuḥāra to Shīḥān"), so the 1806 tents stood by the town's own fields.

## v121 — the original texts (26 Nov 2026)

Chapter 4 faith entry: cites Philostorgius (Walford 1855; Bidez 1913) and Sozomen (NPNF; Migne PG 67) directly; Robin 2021 on the 380–384 break and on Theophilus's mission (p. 186); the gods of al-Azd from the Book of Idols (Faris 1952), labelled inference for Ghassān; Faris file named in the swords note; al-Maʿlūf caution on Shahîd p. 333; the two Shahîd 1989 works told apart. LITERATURE.md: Shahîd's 1989 article now held.

## v120 — Shahîd, “Ghassān post Ghassān” (25 Nov 2026)

Chapter 4, “When did we become Christian?”: adds Irfan Shahîd's 1989 chapter (from David's page photos). p. 333: the Ghassanids who stayed in Bilād al-Shām remained Christian, and many Christian families of the Ḥawrān, Lebanon and Jordan trace their descent to them. p. 327: Ghassanids who were Monophysite before Islam appear as Orthodox two centuries later.

## v119 — what we were before, and how the faith reached us (24 Nov 2026)

- Chapter 4, "When did we become Christian?" gains four paragraphs: the faiths before (ʿAlmaqah in Yemen, Ḥimyar's turn to Judaism, the Arab idols, Aelia's Jupiter), how Christianity reached the Arabs (Theophilus, Ḥayyān of Najrān, Zokomos, the martyrs of Najrān), Ghassān's own church (St Sergius, Theodora's bishops, the swords at Manāt) and how the line became Greek Orthodox (Zahran after Rabbath; al-Btoush on Karak's see under Jerusalem). Sources: Robin 2002, Shahîd 1984/1989/2002, Masalha 2018, Zahran 2006, al-Btoush 2024, Ibn al-Kalbī (source note).

## v118 — when did we become Christian? (24 Nov 2026)

David: "When were we converted to Christianity? Spell this out more clearly in the book and cite it." A new entry in chapter 4, after "The hills become Christian", gives the answer in two parts: the people of these hills became Christian in the fourth and fifth centuries, mostly by conversion; the Ghassān of the family tradition were Christian by about 500 (Shahîd 1989, pp. 74, 120, 127 n. 31, 527: Amorkesos's Ghassanids "had embraced Christianity"; the new wave of 502 "adopted a Monophysite form of Christianity"). No record names the family's own conversion, and the Ghassanid descent stays labelled as tradition.

## v117 — the tradition's date for leaving Yemen (23 Nov 2026)

David: "3 sounds good". The family tradition's date for leaving Yemen is now ʿAdnān al-Ḥaddādīn's, as Shāhīn prints it: "the middle of the fifth century", not the presentation's "about 300 AD". The tradition's dam date fits the breach of 455; the departure still stands before 250, by the inscriptions. Figure 4.2 now shows both the tradition and Ghassān in the north by about 250. Rāshid stays at generation 66 (David: "2 YES"); 1186 stays the first mention (David: "1: keep the date").

## v116 — open facts answered from sources (22 Nov 2026)

David: "for the missing facts look up reliable sources and put them in the literature folder". Source notes are in Literature/_Sources_2026-11-22.
- Corrected: residency revocations 1967–1994 are 130,000 for the West Bank (HRW 2012, p. 6; the 140,000 is the army's own all-areas figure). Kuwait: 350,000–400,000 before the war, 50,000–80,000 left (Middle East Watch 1991). Psagot wholly on al-Bīra land, Beit El on Dūrā al-Qarʿ, al-Bīra and Baytīn (ARIJ).
- Added: Gophna sold into slavery about 43 BC (Josephus, Ant. XIV.275, 321); ṣumūd and Raja Shehadeh's "third way" (IPS); the broadcasting tower and building destroyed, December 2001 and January 2002 (CPJ, PCHR), and the 1936 transmitter (Stanton); the general strike of 18 May 2021; the 2025 northern camps operation (UNRWA, OCHA) and the June closure (WAFA, OCHA); the lands of Modiʿin Illit (ARIJ/POICA).
- Answered: the 1967 twin-town figures (without and with the camps); ruling 19 now in the text (one Karak tradition, not two witnesses); Karak's Christian share; diaspora ranking by Shāhīn and Shaheen; no register names al-Ḥaddādīn (Fig 0.1, Fig 1.3); al-Maʿlūf and Dr Philip Maʿlouf spelt one way; Steadfast "Most facts"; bibliography's 5,080 is the 1945 population.

## v115 — fact check, second pass (20 Nov 2026)

Builds on the fact-check pull request. About 45 more corrections, each checked against the source on disk:
- Maʾrib dam: the first breach is 455 (not 449–450) in the chapter, the reconstruction and Fig 2.4 (620–680 m long, 15–20 m high, abandoned 570 or 575).
- Tell en-Naṣba layers: the family arrives at the third layer from the top.
- Fig 0.1: link six is five generations; link four is nine. The closing aims the doubter at link three.
- Distances: Tell en-Naṣba two kilometres, Ṭaybeh eleven; 42,122 is a PCBS projection; Fig 2.2 "settled by our families 1561–62".
- Ghassān in South Arabian inscriptions (not "twice"); Karak's loss of forty households dated 1538–1596; Oppenheim fits the Karak register of 1596.
- Spans: forty-seven years, about ninety years apart, seventeen years 1905–1922, J-Z640 three thousand years.
- Gobat 1846–50; Katie Gabriel forty-one years; the mill and Farraj dates with the second source's year beside them; Yūsuf ʿAudeh named as Shāhīn's man too.
- 1953 and 1967 counts credited correctly; the timeline puts the British entry on 29 December 1917, as chapter ten does.
- HRW about 140,000 revocations; the 2011 Tamimi date; Sinai 1956 with Britain and France two days later; Ofra fourteen years; Fig 12.2 runs 1596–2021.
- From the movie, checked against the Literature folder: the et-Tīreh church dig (Houdalieh 2016); the 1124 raid on Magna Mahumeria (Pringle); why Mamluk Ramallah emptied (Ḥammūdeh); the 5,500 driven from ʿImwās, Yālū and Bayt Nūbā (UN-Habitat, Nīrūz); ʿAdlī of Dayr Ghassāna (Barghouti) and the three leaderships arrested (Nīrūz); nine houses in ten raided and twenty-five in the morgue in 2002 (Nīrūz); Area A at 18 per cent; the 2025 olive harvest and al-Mughayyir (OCHA 335). Karīm Khalaf first elected 1972 in the young readers' pages.

## v114 — maps on the desktop page (18 Nov 2026)
David: "the maps in the book need improvement".
- On wide screens a margin note could run over the top of the next map (figures 3.3, 4.4, 11.5). Figures now start below any margin note beside them.
- Captions said "the ochre circle/ring is the site of Ramallah", but the maps draw a red ring. Now "the red ring".

## v112 — Ṣabra's witnesses, his brothers, and "founded" (18 Nov 2026)
David said yes to all three held rulings.
- Ṣabra as Rāshid's brother: one Karak tradition written down three times (ʿAdnān 1953, Abū Rayya 1980, the Karak wheel 2024), adopted by Shāhīn (1982); not four independent witnesses. Mogannam's p. 18 argument is Shāhīn's.
- Ṣabra's brothers: both versions printed; ʿAdnān alone adds two unnamed brothers at Bayt Jālā and al-Salṭ.
- "The hill Ramallah would be founded on fifteen centuries later" is now "the hill on which Ramallah now stands" (text and figure).

## v111 — 18 November 2026: two fixes to the desktop page

- **The bibliography at the back** was squeezed to 44 px wide on screens 1240 px and wider. Its articles sit inside nested `.wrap` boxes, and the desktop margin for notes (`padding-right:340px`) was taken off at every level. The page ran to 1.65 million pixels instead of about 555,000. The margin now applies to the outer column only (`src/desktop.py`).
- **Margin notes** for a paragraph with more than one note appeared in reverse order (480, 479, 478…). Each is now placed after the last one, so all 50 such paragraphs read in order.
- QA: no overflow at 1280, 900 or 420 px, no broken anchors, no page errors.

## v110 — the 26 questions, answered from the shelf (18 Nov 2026)
David: "use all the literature to answer the question when you can resolve things give it a potential range". Rulings in history/editorial/QUESTIONS_FOR_DAVID_2026-11-18.md.
- Manāra: decreed 1982, taken down 1983, rebuilt 1999 to July 2000 (Shibli; Shaheen 2005). Town hall: Moshe Biton 1982 to 28 Sep 1986, then the appointed council (Nayrūz).
- Jordanian citizenship from 20 Dec 1949, confirmed 1954. The king at the Ramallah conference of 26 Dec 1948 and again from 2 Jan 1949. Ramallah Foundation founded 1943, incorporated 1944.
- Shāhīn 1982 is 807 + 77 pp. (894 page images). ʿAudeh: newcomers attached to the ʿAwwād. Cadora was mayor 1943–47; the 1946 councillor is almost certainly him (inference).
- Musa Khaleel was mayor 1927–32. The typhus 30% is Shaheen's count. Maʿlouf alone until Dr Crouper (1900). Some seventy years of parish school before Gobat. 1834: three Palestinian accounts. 1706: two documents, July and August.
- Chapter 3 is link four. The dam's date moves; Ghassān's departure stays before about 250.
- Dissard to Cadora is half a century. The Ḥaddādīn rest at Maʿīn (Shāhīn's Arabic). Plateau Christian life "much reduced and possibly interrupted". The 1374 village is a queried reading. The 1553–54 register names the Kasābra, not the Ḥaddādīn.
- Held for David: Ṣabra's witnesses, Ṣabra's brothers, the "founded fifteen centuries later" wording.

## v109 — desktop reading layout (18 Nov 2026)
David: "the desktop view is hard to read, the mobile version is great". Screens 1000 px and wider only (src/desktop.py); phone and print untouched.
- The phone's calm page reused on the desktop; one reading column of about 75 letters, larger and darker text.
- From 1240 px: footnotes beside their paragraph in the right margin (sidenotes); figures a little wider than the text.
- From 1600 px: a chapter list at the left edge that marks the chapter being read.

## v108 · 18 November 2026 · the review's last items

The second read of the editorial review (18 Nov 2026), after v106.

- Entry date labels in BC and AD, like the text (16 entries); ranges unspaced.
- "after c. 1300" becomes "from about 1300"; "d." and "fl. c." spelled out in prose.
- Bayt Jālā in a caption; Dr Saʿdallāh al-Qassīs as in the mayors' table; Ramle and Lydda in the camps table; "Jumping ahead" gone.
- Steadfast: the memorial line now leads with the Palestinian count (PCBS, 49 children, 2000–2009), with B'Tselem's 104 as support; B'Tselem labelled on the demolition lines; the 1948 question no longer says "doubled".

## v107 — 18 November 2026: the open questions answered from the literature

David: "Use all the literature to answer the questions; when you can't fully resolve things give a potential range."

Five research passes went through the shelf (`Literature/_Text`, English and Arabic), then the web where the shelf had nothing. The full list, with every question, its status, the answer, the sources and what was searched, is `docs/ANSWERS_v107.md`.

- **New: "What we have found."** `src/answers.py` puts a green-ruled box immediately before each chapter's "What we still don't know". Only answers graded resolved or a range, at medium confidence or higher, are printed; each gives the question, its status, the answer and a source line. Web-only and Israeli sources are labelled as such in the source line. Answers placed: ch. 1: 3 · ch. 2: 2 · ch. 3: 1 · ch. 4: 2 · ch. 5: 0 · ch. 6: 4 · ch. 7: 5 · ch. 8: 3 · ch. 9: 3 · ch. 10: 8 · ch. 11: 3 · ch. 12: 3 · closing: 1 (38 in all).
- **Answered (resolved):** no Iron Age village reported under the old town (Raddana is ours); Qalāwūn's deed is lost, cited in court in 1565 (678 AH) and 1644 (640 AH); no Christian Ghassanid named at Karak or Shawbak; the 1596 register repeats the 1562 names; the 143 Karak households are from TD 970, about 1538; the 1820 feud was the Shakara's; the Rafeedie story is in Grant (1907) and Nīrūz (2004); Judge Edward Rafeedie's parents were of al-Bīra and Ramallah; the 1929 shoemaker; the 17 May 1944 radio raid (web only); who brought the 1946 election case; Yūsuf Qaddūra the councillor is the historian; the Ḥasāsna are the Hasasneh; 1,500 of 6,000 by 1946; Shāhīn's 13,500 is Jordan's 1953 count of the town.
- **Answered as a range:** the first terraces (c. 1200–1000 BC at Raddana; an earlier start unproven); Shuqba (c. 70,000–50,000 years, estimate); the Natufians (seasonal to year-round, by site); the Philistine source (Aegean to Iberia); Gerizim (c. 450–330 BC; parting hardened c. 110 BC); al-Ḥārith's house (to 602, fighting in 613); Maʾrib (after 558, before c. 620); the journey (left c. 1539–1553); the village of Niʿma's contract (probably Jifnā); Rāshid's father (Ṣaqr most likely); 1561 on the Karak wheel (the court record of 1 April 1561); Ḥadīd (firm reading, identification unproven); the first families (names from 1553 to 1605); 1565–1800 (about sixteen datable items); St Andrew's (begun 1887, opened 1888); the WWI dead (five to twelve named, about thirty remembered); conscription (law 1909, call-up 1914, hard draft c. 1916); 1938 (George al-Saah named; counts of the dead from five to eighty); al-Jalazūn's lease (UNRWA from Jordan, c. 1950, 253 dunums); Jordan's radio to Amman (1956–59, Ramallah transmitter to 1967); the first-intifada dead of the district (49 to Nov 1989; 70–100 overall, our projection); the Federation's incorporation (1959); the Muslim majority (most likely the 1970s, before the mid-1980s).
- **Still open:** the Jericho tower; a chain of fathers from al-Ḥārith to Gharandal; a contemporary witness to Jabala at the Yarmūk; the Ḥaram papers on our district (Müller's 1306–08 guarantees, Rapoport's pages); the Syriac Chronicle of 1234 beyond its English parts; the two Ḥaddādīn clan histories; a paper of 1834 naming Ramallah or al-Bīra; the town's own record of November 1956 and November 1966; how the 1946 case was decided, exhibit P.5 and the *Filasṭīn* of 7 April 1946; the names of the dead of 1938 and of the first intifada; the day the Federation was filed. Each "What we still don't know" paragraph now keeps only these, with the readers' invitation.
- **Body corrections:**
  - The closing: "the Turkish census book … He cites it for a figure of 13,600 souls, almost certainly the district rather than the town" → the Ottoman census book of 1904–1906, cited for names and births; 13,500 is Jordan's 1953 count of the town (Shāhīn, English p. 27, Arabic p. 22; already in ch. 11).
  - Ch. 6: "26 July 1374" / "late July" → **18 July 1374** / "mid-July" (7 Ṣafar 776, Julian, by the tabular conversion).
  - Ch. 6: Qalāwūn — added that a court record of 1644 dates the endowment to 640 AH, 1242–43 (Rabāyiʿa 2008, p. 102, via Ḥammūdeh n. 18).
  - Ch. 6: "the Ḥaram al-Sharīf documents of the 1390s … where Ramallah cultivators guarantee a yearly sum to the Hebron endowment" → documents of the fourteenth century in which village headmen pledge crops to the endowments of Jerusalem and Hebron, eight of them in 1306–08, with Ramallah named among the villages by a recent study. Text and note now agree.
  - Ch. 7: the 1596 register → it repeats the 1562 Christian names and adds nine Muslim households (Shaheen 2005, II, p. 22); "we have not yet read them" removed.
  - Ch. 7/9: the 143 Christian households at Karak → from the register TD 970, about 1538, not 1562 (Ḥammūdeh n. 57, citing Abū al-Shaʿr p. 80).
  - Ch. 8/9: the 1820 feud → the Shakara, as Cadora and Shāhīn tell it; Shaheen's "Sharaka" a slip (the Sharaka's own quarrel was c. 1850). Also in the timeline test edition.
  - Ch. 9: St Andrew's → begun 1887, opened 1888 (Nīrūz pp. 286–87, citing Faraḥ 1991); Cadora's 1855 the start of the mission's work.
  - Ch. 9: Judge Edward Rafeedie → printed as the son of Fūteh (Fred) Rafeedie of al-Bīra and Nabīha Hishmeh of Ramallah (Shāhīn's Arabic genealogy; Family Tree Book v117); the "Not printed … no source names their town" item removed.
  - Ch. 10: "about thirty" WWI dead → Shāhīn and Shaheen count about thirty who died in the Turkish army; Nayrūz's about thirty are those who went at all; the tree names five.
  - Ch. 10: the 1946 file → Ḥasāmna → **Ḥasāsna** (the Hasasneh; PDF pp. 63, 122); the case was a petition against Jalīl Ḥarb, brought by the Jābir side; hearings ran from 29 October to 7 December 1946 (notes dated 29 Oct, 9 and 23 Nov, 7 Dec); Mūsā Khalīl was the petitioners' first witness, not a witness for the committee; Yūsuf Qaddūra the councillor is the historian. The vote table (Qaddūra 236) agrees with the lawyers' result sheet.
- **Not changed:** George Saah's date (16 November 1939, WAFA); the register figure "Dār Jiryis to 43 or 13" (Mūsā Khalīl's "13 from Dar Jiries" counts Dār Jiryis men in district 2, as his 32 for Dār Ibrāhīm against its register of 55 shows, so it does not settle the register); 2 November 1946 as a hearing day (not confirmed on the scan).
- **Build:** `src/answers.py` hooked into `render()` in `src/build_v5.py`; `.found` styled like `.wwsdk` with a green (#007A3D) rule, in the screen, phone (`src/reader.py`) and print (`tools/build_print.py`) styles; the reader's evidence fold and the family edition keep the box with the chapter's close.

## v106 — 18 November 2026: one voice, all the way through

David: "When you're done do a full editorial review and make all the necessary corrections and additions to ensure that we have a consistent voice all the way through."

- **`docs/STYLE.md`** is new. It gathers on one page the rules the book already follows: v64 "One voice", v78 "Smooth everything", the place forms and the numbers.
- **About 204 changes** across every chapter, the closing and the bibliography (`docs/EDITORIAL_v106.md` lists each one, before and after). They fall into six kinds:
  - **Self-reference:** the book no longer talks about its own editions or research history ("as printed in earlier editions", "until now we had", "now that we hold it").
  - **Voice:** it speaks as "we" throughout, and every chapter closes with the same readers' invitation.
  - **Places:** they are spelled as on the maps: al-Bīra, Bayt Jālā, Baytūniyā, Ṭaybeh, Lydda and Ramle.
  - **Jargon:** terms are explained at first use (janissary, dragoman, mejīdī, qāʾimmaqām, Y-DNA).
  - **Clarity:** long or repeated sentences are made plain.
  - **Tone:** a few judgements are calmed or attributed.
- **Not changed:** no facts, numbers, dates, quotations or citations.
- **Kept:** the six correction boxes David kept in v77.
- **Checks:** all editions rebuilt; qa_final shows no overflow at 1280, 900 or 420 px, no broken anchors and no page errors.

## v105 · 18 November 2026 · the war list folded in, Steadfast, three charts

David, 18 Nov 2026: "Fold it in", then "everything is non-commercial" and "ok to use" (PMDA and credited Israeli archive photos, for the next round).

- **Chapter 10.** The First World War dead named in the family tree's notes; the barricades of 1 October 1938 (Qandaḥ, in Nayrūz p. 96). Photos: Dr Jameel Izhaq, the Shaheens' fig grove, four elders of 1916, George Saah, Dr Daoud Mikhail in 1936, the Matson air battle of 1 October 1938, the Trans-Jordan Frontier Force, Edward Salamy in US uniform, the High Commissioner with ʿIsa ʿAkel.
- **Chapter 11.** Ayyūb Mīkhāʾīl's date settled as 18 April 1948 (David). Photos: refugee children fed in 1949, the National Security Force at Suez, the Scouts in the National Guard, Ṭalʿat Ḥarb in al-Qashla prison.
- **Chapter 12.** The $300,000 and the Sons of Ramallah society (Nayrūz p. 315); Luʾay of Dayr Ghassāna (Barghouti p. 75, dating labelled as inference); WAFA's 17 dead of the governorate in September 1996; PCBS's 182 dead, 49 children, 2000–09; the hospital-yard burials of April 2002; 21 deaths in custody (WAFA); demolitions (B'Tselem, support only).
- **Three charts** (src/build_figs9.py): the dead of the district by year, demolitions by year, and the share of the family tree born abroad by decade.
- **Steadfast** (src/steadfast.py): the close of chapter 12 for younger readers, from the Steadfast doc: the four answers by era, the memorial (names to 1967, counts after), and the youth-group page. Budrus's "eight months" and the Qaddūra-camp line are left out for want of a source.

## v104 — 18 November 2026: the War list sources on the shelf

David: "There were some new literature added to the literature folder … make sure that it is added to the shelf."

- **159 files** the War list work added to the Literature folder on 17 November are now in the bibliography (`assets/AFRP_Ramallah_Bibliography_v6.html`, and the same file on the Drive). There are **40 new entries** in a new section, **XXXI I, "The wars and the occupation: sources gathered 17 November 2026"**, grouped by who made them:
  - A: the UN and the courts;
  - B: Palestinian human-rights organisations, including the PCHR weekly reports of 2001–2004 as one entry;
  - C: Israeli and international organisations, including the B'Tselem fatality and demolition data;
  - D: OCHA and the World Bank;
  - E: scholarship;
  - F: press.
- The second OCR copy of Haddadin's *Dawlat al-Ghasasina* joins that book's entry.
- The bibliography's count is now 567 entries. Every file on the shelf is named in it.
- Penny Johnson's two JPS articles came in with v102.
- The pass is in Claud_Migration `literature_reorg/shelf_pass_4.py`. It never renames or deletes a source file. The `_Text` copies made by the War list work were already in place.

## v103 — 18 November 2026: photographs, charts and maps for the wars

David: "look at the War list Thread … make a plan and give me options … I would also like to get a chart photos and figures to help". Then: "everything is non-commercial", and photographs from Israeli archives are "ok to use". This is Phase 1 of the plan (Claud_Migration `book_gaps/wars_visuals_plan.md`). The text of chapters 10–12 is unchanged.

- **17 photographs** (`img/conflicts/`, listed with source and rights in `img/conflicts/SOURCES.md`). Each is set among the paragraphs of its entry:
  - WWI: two Australian War Memorial views of Ramallah, 1917 and 1918.
  - The revolt: two Matson photographs, 1936 and 1938.
  - 1948: Lydda in July, and Bayt Nabālā.
  - The refugees: al-Jalazūn in the early 1950s.
  - June 1967: two by Boris Carmi in Ramallah, and the Allenby Bridge.
  - The first intifada: a women's march, and al-Amʿarī after curfew.
  - 2002: the Muqāṭaʿa, twice.
  - The Wall: Qalandiyā 2004, Bilʿīn 2010, and al-Mughayyir 2024.
- **Four figures** (`src/build_figs10.py`):
  - **Chart, "A century of wars around Ramallah, 1911–2025".** The chapter-12 table drawn as one timeline. The table's rows now live in `modern.WARS_AROUND_US`, so the chart and the table cannot drift apart.
  - **Chart, "The settlements around Ramallah, by the year each was set down".** From ARIJ's table 34 (2015 profile), with the settler totals and the 2025 outposts the text gives.
  - **Map, "The front, March to September 1918".**
  - **Map, "The armistice line and the raids, 1949–1967".** The West Bank outline is after Natural Earth.
  - Both maps have phone plates.
- **Map style:** a new mark for a line drawn by an army or a treaty (`LINE_ARMY`), added to `docs/MAP_STYLE.md` and `map_style.py` first, as the guide asks.
- Terrain caches: `front1918.json` (173 KB, 200 m contours) and `raids4967.json` (55 KB).
## v102 — 18 November 2026: the school closures of the First Intifada

David: "Please add them." The "What was happening" box for the First Intifada (chapter 12) now tells the closures on the ground in Ramallah: Birzeit shut by a phone call on 10 January 1988; all 800 West Bank schools shut on 2 February 1988; home teaching banned, so six families on one Ramallah street were stopped the afternoon they began in October 1988; the Friends Boys School told to stop sending homework; the Friends School meeting about 60 days in 1989–90; and Ramallah people in America raising more than $300,000. Sources: Penny Johnson in the *Journal of Palestine Studies* 17:3 (1988) and 18:2 (1989), both now in the bibliography (section XXXI D, 527 entries), and Nīrūz p. 315 for the $300,000.

## v101 — 17 November 2026: the Dibbīn family, and Cadora as a Saah

David: "Double check the dibbine question based on data and literature", then "Cadora is a Saah not a newcomer", then "Go".

- **Dibbīn is east of the Jordan, in sight of Jerash.** Shāhīn (1982), Cadora (1954), Nayrūz ("al-Dubaynī"), Robinson (1841) and Peake (1935) agree on this. No source on the shelf puts the family in Lebanon.
- **The date.** Shāhīn's Arabic text (p. 17) gives **1860**, and his English text "around 1855–60". Cadora gives 1880. The book printed only Cadora's year. Both are now printed. Shāhīn's year fits the sons: Elias was at the Friends' clinic in 1891 and was mayor from 1908, and his brother Yūsuf's daughter Saʿda married in 1906. Shāhīn's details are added too: Nazareth before Ramallah, Ḥanneh Yaʿqūb Slīm of the Sakrān family, the ʿAwwād clan, and Ḥanneh as the town's midwife.
- **Cadora is a Saah.** The paragraph heading "Cadora's dates for the newcomers" read as if the Cadoras were a newcomer family. It is now "The newcomers, as Joseph Cadora of the Saah clan dates them", and the text says the Qaddūras are a Saah family.
- **Map, "Where the newcomers came from":** ʿAudeh al-Dibbini reads "1860 (Shāhīn) · 1880 (Cadora)". The caption now says four families have two dates.
- Not in this repo: the film narration (v7, line 184, "Dibbine in Lebanon") and two family tree points, listed in Claud_Migration `book_gaps/dibbin_question.md`.
## v100 — 17 November 2026: the Justinian mosaic

David: "You have the rights for the Justinian photo." The San Vitale mosaic of the emperor Justinian and his court (Ravenna, about 547), used in the history movie, is now a plate in chapter 4 under *Al-Ḥārith ibn Jabala, named in Greek*, the entry where Procopius says Justinian gave al-Ḥārith "the dignity of king". Image: `img/period/justinian_ravenna.jpg`. No text, dates or findings change.

## v99 — 17 November 2026: two figures from the history movie

David: "There were several images and graphs and photos … added to the movie, can you use any of these in the book?" Each of the movie's 60 frames (Drive, Family Tree / Video / History – The Roots of Ramallah) was checked against the book. Most of them came from the book in the first place: the photographs are this repo's `img/` plates, and the villages chart, the 31-generation void, the town tripling, the Maʾrib road and the Khalaf photograph are already here. Two pictures were new, and both are redrawn in the book's own styles (`src/build_figs8.py`):

- **Figure 7.6 · Chart, *One hill, in thirds and in fifths*** (in *The people of Ramallah speak*): the court's division of 1 April 1561, one third to the Muslims already on the hill and two thirds to the Christian newcomers, set above the tradition's fifths among Rāshid's five sons. It is a v80 phone-first plate.
- **Figure 8.4 · Map, *The Saah builders: to Acre, to Safad, and home*** (in *New families arrive*): Cadora's story on terrain. All three moves are remembered (ochre), and the walls of Acre are standing evidence. The terrain cache is `data/terrain/acre_safad.json` (76 KB). `phone_maps` gives it a phone plate, and `check_redraw` passes.
- Both titles are added to `FIG_KINDS` and to `KEEP_NEW` in `tools/restore_svg.py`.
- Every word on the two plates is in the book's own text already. No dates or findings change.
- The print HTML editions were not rebuilt (no Playwright on this PC). Run `python3 tools/build_print.py` to pick the two figures up.

## v91 — 16 November 2026: the last two lot-review items

- **Bibliography:** Section XXXI G gains the 12 November evidence review, `Haddadin_Literature_Evidence_Review.pdf`. The count in the masthead now reads 525: 523, plus the v90 clan-roster entry, plus this one.
- **docs/SHELF_COVERAGE.md:** the Nayrūz 2004 row now names the two scans on the shelf.
- The print HTML editions were not rebuilt in this pass (no Playwright on the PC that did it). The companion's bibliography will pick up this entry at the next print build.

## v83 — 14 November 2026: Ramallah from 1914 to today, in the chapters we have

David: "Let's make the more recent history more enriched … the wars … the intifadas, the occupation … up to today … the way you would see it recorded in a Palestinian history museum." He chose option A, "Enrich chapters".

All the new text is in `src/modern.py`. `build_v5.py` changes in two lines.

- **Chapter 10:** adds *Snow, then the earth shakes* (1920, 1927) and *The Second World War* (the Trans-Jordan Frontier Force certificate of Elias Nasrallah Oudeh). There is also a letter from the front of December 1916.
- **Chapter 11:** adds *The town guards itself* (November 1947 – May 1948, from Cadora's chronicle as acting mayor) and *Under the Jordanian crown* (1949–1966). Two more refugee photographs of 1949–50 are added.
- **Chapter 12:** adds *Occupation, and the mayor in Houston* (1967–1982), *The first intifada, and the Authority* (1987–2000), *The second intifada and the siege* (2000–2005) and *The Wall, a capital, and our own people* (2002–2025).
- **Each new entry is built like a museum room:** a short story, then *The record* (a compact panel of dates and documents), at most one testimony for each era, and one or two photographs.
- **Photographs:** 11 Shaheen plates AFRP holds, and three Library of Congress photographs (no known restrictions). The three are the opening of the Palestine Broadcasting Service at Ramallah in 1936, the 1927 earthquake at Nablus, and a Ramallah woman in colour, 1935–46. The other eleven downloaded LoC items and the permission-needed items are listed in `docs/MODERN_IMAGES.md`.
- **Sources:** Palestinian and Arab sources first: Cadora, Shāhīn, Shaheen, al-Farḥān, the municipality, Birzeit University, Taraki, the Institute for Palestine Studies, ARIJ, al-Haq and the PLO Negotiations Affairs Department. United Nations and press reports are cited for dates and counts.

## v82 — 14 November 2026: every figure and map readable on a phone; the old pages in the family edition

No dates or findings change.

**Figures** (`src/build_figs7.py`, put in place by `src/phone_figs.py` after `figure_tidy`): the 23 older 860-unit charts, diagrams, timelines and tables are redrawn in the v80 style, 400 units wide, with nothing under 14 units (11.5 px on a 390 px phone; before, 3 to 6 px). Nothing is retyped: the text is read from the drawings v81 printed, frozen in `data/fig_v81/` by `tools/freeze_v81_figs.py`, and `tools/check_redraw.py` checks that every word of each old drawing is in its redraw. Wide rows become stacked cards, horizontal time axes become vertical, and the drawn pictures (terraces, the dam, the wheel) keep their artwork with numbered keys. `restore_svg` and `post_restore_fixes` still run underneath, unchanged.

**Maps** (`src/phone_maps.py`): each of the 11 maps gets a phone plate beside the full one. Each panel is cut out at phone width with all its artwork; every name is set again at 14 to 15 units with a halo, at its own place; a name that cannot be set without covering another gets a lettered badge at its place and is spelled out under the panel; names on leader lines become lettered badges; the legend is set as rows with their own symbols. Under 760 px the phone plate shows; on wider screens and in print the full plate shows, and tapping a map opens the full plate. `check_redraw.py` checks every word of each full plate is on its phone plate (graticule figures are set where they fit).

**Old pages:**
- Family edition: the twelve source-page scans (the 1186 charter, Shāhīn's founding page, the 1562 endowment register, the 1553–54 Bayt Jālā census, Seetzen, Robinson, Guérin, the 1896 loan agreement, the 1919 *Mirʾāt al-Sharq*, the 1946 notice, the committee's result and the ballot) are back: beside their story where the full book prints them in the story, in the chapter's photo essay where it prints them in the evidence, each with the first sentence of its caption and its source line.
- Main book: every chapter that has old-page scans shows them once (chapters 6 to 10). The repository holds no old-page scan that is not printed except the second copy of the 1186 charter, left out in v80 as a duplicate.

## v81 — 14 November 2026: the family edition, quieter figures, three findings

**Three findings** (approved by David, "All of them"; from the text-mining report of 14 November):
- **The water called Ghassān.** The Yemeni geographer al-Hamdānī (d. 945), *Ṣifat Jazīrat al-ʿArab* (ed. al-Akwaʿ, PDF p. 141), puts "the place of the water that used to be called Ghassān" at the lower end of Wādī Rimaʿ, and his editor says it is still known there. With Ibn al-Kalbī, two independent Arab authorities place the water in the Tihāma of Yemen. Chapter 4 says so in the story and the evidence, and its "What we still don't know" no longer lists the place as unknown.
- **1967.** Ramallah was 59.4 Christians in every hundred of known religion (Israeli census of 1967, introduction p. XII), in place of 57 per cent; the count was taken on 21 September 1967, under curfew. Marked as an Israeli state source, cited for its count.
- **1946.** The notice to Ramallah's voters of 28 March 1946 is signed by ʿĀrif al-ʿĀrif, the historian of Jerusalem, then acting Assistant District Commissioner (ISA P-213/40, PDF p. 81).

**Family edition** (`tools/build_family.py`): `out/Roots_of_Ramallah_Family_6x9.pdf`, 6 × 9 inches. The story half of every chapter, word for word, with no evidence halves, tables, note numbers, evidence labels or correction boxes. It adds a timeline of the whole story, a timeline at the head of each chapter, a photo essay after each chapter (every photograph the full book prints for that era, two to a row), and three family panels: the Saah (sentences of the full book, checked word for word by the build), the five sons, and the emigrants. Chapters start on the next page, with no blank versos.

**Figures:**
- The 23 older charts, diagrams, timelines and tables (`src/figure_tidy.py`, run by `restyle.py`): lines in full capitals are set in small capitals; a heading inside a drawing that repeats the figure's title is dropped; text is enlarged by the largest factor at which nothing collides (5 to 35 per cent on 17 of them), measured by `tools/fit_figure_text.py` into `data/figure_text_scale.json`. Maps are left to the map style.
- Five figures whose drawings print their sources in full no longer repeat them in the caption (6 sovereigns, the scattering, the road the family walked, the Karak wheel, Shāhīn's town plan).
- The 1919 *Mirʾāt al-Sharq* plate now comes before the 1946 election plates (it opens the 1938 entry), so chapter 10's plates run in date order.
- Print: tall phone-first charts are capped so a chart and its caption share one page.

## v80 — 13 November 2026: pictures beside their stories, charts a phone can read

No dates or findings change. The pictures and charts do.

- **Shaheen plates.** 27 new portraits and scenes from the Shaheen collection (`img/shaheen/CATALOGUE.csv`), each placed in the entry it belongs to, with a short caption and its rights line. About 30 plates that sat at chapter heads now sit beside their entries, spread through the text; every placement is checked against the entry's era. The duplicate 1186 charter plate is gone.
- **One numbering.** Every figure, map and plate is numbered by chapter ("Figure 7.3 · Portrait"), front matter as 0.n; the kind (Portrait, Scene, Document, Map, Chart, Diagram) shows on each.
- **New phone-first charts** (`src/build_figs6.py`, 400 units wide, no text under 14 units): the churches and schools, 1776–1925; the households, 1525–1596, with the neighbours in 1596; Karak's Christians counted and named; the Ḥaddādīn and the Ḥalasa; the emigration, 1901–1975; the population, 1838–2021; five sons and eight clans; what the land gave; the camps and their people. The nine-link ladder is redrawn for every chapter.
- **Removed:** "The peoples of this land … overlap", "The whole story on one scale" and "Ramallah among its neighbours, 1596" (now inside the households chart).
- **Maps:** Adhruḥ spelled as the sources spell it; the Dead Sea note added to four maps; the Fig 19 crossing labelled "across the Jordan"; al-Lisān placed on the Karak map.
- **Figure wording:** the figures state what the record shows, with no correction language; Figure 7.6 follows the text (1538–39; early 1600s).
- Print and phone builds both regenerate; the print rules size the ladders to the page.

## v79 — 13 November 2026: two editions from one source, set as a book

No words or facts in the book change. Only the layout does.

**Phone reader** (`src/reader.py`, run at the end of `src/restyle.py`):
- EB Garamond throughout (`assets/fonts/eb-garamond/`, SIL Open Font License), a calmer page with more white, and no coloured badges, rounded cards or heavy bands on phones: labels are small capitals in ochre, panels are set off by a hairline rule.
- Each chapter opens with a different picture from its own era, a large numeral, the dates on their own line and an epigraph from a source quoted in that chapter. Matson stereographs show their left frame. A drop cap starts each story.
- On screens up to 700 px, each chapter's evidence half is folded under "Show the evidence"; links into it open the fold. "What we still don't know" stays open.
- A "Next chapter" link closes each chapter. Figures fit the screen and open full size on a tap; pinch-zoom still works.
- The 15 Library of Congress photographs are now read from `img/loc/` (branch `loc-images`), so they show offline too.

**Printed book** (`tools/build_print.py`, Paged.js 0.4.3 vendored in `tools/vendor/` under its MIT licence):
- `out/Roots_of_Ramallah_6x9.pdf`: 377 pages, 6 × 9 inches. EB Garamond embedded, 10.8 pt on 1.42, justified and hyphenated. A title page and verso, a contents page with page numbers, running heads (book title on the left, chapter on the right) and folios.
- Every chapter opens on a right-hand page of its own: its picture (full bleed for the scans held in `img/`; two-thirds of the page with white around it for the 1024 px Library of Congress scans), the numeral, title, dates, summary and epigraph.
- Dates and evidence labels sit in the outer margin as small ochre notes. Drop caps start each story. The evidence half is a quiet indented section; "What the scholars say" and "What we still don't know" are side panels set off by a hairline. Quotations are set large in italic. Figures and photographs run the full text width with their number, title and caption below; terrain maps are rendered once at print resolution to keep the file small.
- The main book ends with John Mogannam's chart, a short Further reading (fifteen titles taken word for word from the bibliography) and the References. The annotated bibliography and the test harness are printed in `out/Roots_of_Ramallah_Companion_6x9.pdf` (411 pages).
- Every photograph is embedded; one not held in `img/` is left out of print rather than printed as an empty frame. Neither PDF is committed (see `.gitignore`); run `python3 tools/build_print.py`, with `PRINT_CHROMIUM` set to a Chrome binary if Playwright's own is not installed.
- The phone/desktop book grows by 20 KB (3,120,811 to 3,141,123 bytes).

## v78 — 13 November 2026: the book stops talking about its own past editions

David: "Smooth everything." About forty passages in the text, notes and figures that described this book's own earlier mistakes ("earlier editions of this book…", "an earlier draft…", "is withdrawn", "corrected here for the first time", "our earlier versions") now simply state what is true, with every citation kept. Disagreements between named sources are still printed both ways. The six kept correction boxes are unchanged. The preface now says a box marks a long-held family belief the record overturns. The stale Jifnā "six kilometres" fix in `post_restore_fixes.py` is removed.

## v77 — 13 November 2026

### Correction boxes retired (David chose "Keep a few")

The text around every correction box already read the corrected way, so the boxes were only a record of past edits sitting inside the story. Thirty-six were found: thirty-three `FIX()` boxes (seven through the `V69` table) and three hand-written ones. Six are kept, each where a belief the family long held was overturned: leaving Yemen "about 300 AD"; the 1186 charter "pledging Ramallah" (with the 1198 "Ramalei" forgery); Ramallah "founded in 1562" or "about 1550" (two boxes merged into one); Ṣabra as Rāshid's son; the church "built 1852"; the Federation "founded 1952". `FIX()` now returns nothing and `KFIX()` draws the kept boxes. This changelog is the record of what changed.

Removed, with what each had corrected (the text and notes already carry the corrected reading and its sources):
- Jericho credited to its Palestinian–Italian excavators (Taha and Nigro), not only to European and Israeli ones.
- The Maʾrib dam: 620–680 m, sixth century BC, about a thousand years; 1750–1700 BC withdrawn.
- Jabala is historical; the conversion story is the legend.
- The dam's later date does not rescue the dam-to-Syria chain.
- "Whether the Ghassanids were sovereign" is not the question that matters.
- A range of about 27–37 generations, not a fixed count.
- People lived on the hill before the families did (Mamluk village; Muslim households 1538–39).
- Thietmar was hosted at Shawbak by a Frankish widow, not by a bishop at Karak.
- One man of a queried "Jifnā al-Jawz" in 1374, not "men of Jifnā".
- Ghassān named as a living people to about 1300–1400, not only to 890.
- The Chabot "Ghassanide" footnote anecdote withdrawn.
- Shahîd's volumes read; his case does not rest on late Arabic writers alone.
- In the registers from 1553–54, not "from the start".
- al-Ḥudayda existed by 1455 but mattered little before the nineteenth century. Kept as a prose paragraph with its note.
- The settlement begins with the court oath of 1561, not the census of 1562. The note moved into the text.
- Karak's 1596 figure is 103 Christian households; the 143 figure was dropped.
- Sijill 48: 22 June 1565 (Ḥammūdeh 29 June), one entry; the deed was shown and does not survive. The note was added to the text.
- The registers do give names (they are mufaṣṣal).
- Ḥadīd is a lead, not a finding.
- Karak and Shawbak are in Hütteroth and Abdulfattah.
- Musil's "ḫ. el-Ḥaddâd" is a ruin, not a lineage.
- The Karak wheel was misread, not wrong.
- The corridor is remembered in both directions.
- Peake records the Ghassanid claim without judging it.
- The "Warda Books 2025" caption is Munther Haddadin's 2024 book.
- Ramallah was Qaysī in 1844.
- Three shaykhs were put to death in 1834, and 1834 broke the system without ending it.
- Twenty-six men of Jifnā were taken for forced labour, not exiled; one priest followed them.
- The population curve shows the 1916 epidemic as an inference.
- 1938: two fights, a week apart, with each witness's count.
- Kaddoura was mayor from 1943 to 1947.

## v76 — 13 November 2026

### The maps (option B, terrain and water)

All eleven drawn maps now follow one style guide, `docs/MAP_STYLE.md`, implemented in `src/map_style.py` (colours, symbols, type, furniture, terrain) and `src/build_atlas.py` (the `Sheet`, `Flat` and `Lin` projections). Figure 11 is a table and is unchanged.

- **One symbol vocabulary:** green = documented, ochre = remembered, grey = context, open diamond = standing evidence, red ring = Ramallah on every map (an empty ring before 1562). Figure 5's periods use a separate violet ramp, so green and ochre keep their meaning.
- **Ground:** hillshade and muted elevation tints from SRTM/Copernicus (AWS Terrain Tiles) on every regional and district map, each raster under 150 KB and cached in `data/terrain/`. District sheets have 100 m or 200 m contours, with the 800 m line drawn bolder as "the ridge". The old "no hill shading" rule is retired.
- **Water:** one blue family; wadis derived from the elevation model, left unnamed (no sourced names yet). Springs are not drawn yet, for the same reason.
- **Frame and type:** a hairline neatline with graticule ticks on the frame, a scale bar bottom-left, a locator inset on the district sheets, the legend under the map, one source line. No place name is under 11 px on a phone.
- **Redrawn:** figure 17 (the scattering) on a real Arabia with terrain, every arrow drawn as tradition; figure 33 (the town plan) as a framed schematic with a north arrow, "schematic, not to scale", and no scale bar.
- `tools/restore_svg.py` now keeps the eleven maps (their text was checked against v60 first). The book grows by about 1 MB, almost all of it the terrain images.

## v75 — 13 November 2026

### The new literature (David chose "All")

The deep reading of the books shelved on 12 and 13 November (report: `history/deep_research/new_literature_2026-11-13/deep_research_new_literature_2026-11-13.md` in the project files). New paragraphs are in the `ADD75` table in `src/build_v5.py`; corrections are inline, with FIX boxes where the book's wording changes its meaning.

- **New:** al-Maʿlūf 1907, p. 371 n. 1, the earliest outside witness to the Karak and Shawbak origin, the Ḥaddādūn and Sharāqiyyūn halves and the Muslim family at al-Bīra, with no Ghassanid claim; Dissard's Muslim allies and Diāb ibn Qaysūm; the Ḥalasa marriage dated (Oppenheim via Chatelard, Connell) and its lasting marriage ties; Jaussen's 1906 Salt case and the bride-price; the Māʿīn move in stages (1892/94, c. 1901, 1909); Seetzen's Ḥaddādīn tents c. 1806 (via Chatelard) and Jaussen's eight Christian tribes of Karak c. 1905, with a row in the Karak table; Karak's Christian quarter, the Gharābā, the Greek metropolitan and the Arab clergy, Tristram's school; Mādabā sharecroppers from Ramallah and the ʿAzayzāt exodus; Zahran's Mamluk claim, traced to the 1991 clan book; Shahîd on Abū Karib, al-Maṣna, Adhruḥ and Ḥātim's king "from Maʾāb to Zughar" (Karak link labelled inference); Shahîd on Dayr Ghassāna; Analekta III dating the interpreter's flight to 17 December 1809, and the guns taken in April 1821; the Ottoman school report of 1903; van der Leest on Gobat, Girgis (15 March 1863), the 1863–64 petition, Nyland and the 137 boys of 1878; St Andrew's 1855 and 1887/1888 printed both ways; Peake's second road for the Ḥishmeh; the gazetteers on embroidery and remittances; what Haddadin 2024 says, without his unsourced "650".
- **Corrected:** Shahîd's source base (the withdrawn v57 claim is false: Syriac records of 684 and 793, ninth-century Arabic writers, Umayyad verse); Jabala is historical and the conversion is the legend; the 684 timeline line (Kalb's council, not a Ghassanid faction); Greek-silence pages are I.1 534 and 562–64; Ṣadaqa called "inferential" as Shahîd does; Peake 1935 only records the Ghassanid claim; the Biskintā Ḥaddād line is a Lebanese family from the Ḥawrān (al-Maʿlūf p. 179); al-Dabbāgh and Kaddoura are one witness for the Qalāwūn endowment; Dissard's "about 1815" and the gazetteers' seventeenth century give way to the register of 1562; the bibliography's "incompatible with a 300 AD migration" line replaced.

## v73 — 12 November 2026

Scan checks on David's PC: Zarifeh ʿAudeh confirmed, the March 1949 count read, Cadora's 1953 school figures added. Small differences no longer noted (David: "No need to note small differences … for the entire book"): seven notes trimmed (a spelling aside, a roster place name, an edition-numbering caution, two page-number caveats, a pending page check, an OCR reading note). Disagreements that change the story are still printed both ways.

## v72 — 12 November 2026

### More from Cadora (David chose "All 24", 12 November)

23 further paragraphs from Cadora, *Remembering Ramallah*, each marked as his account with scan page markers, appended to `ADD72` in the "v72b" block: the 1889 first class by name, the Holy Sepulchre ceiling, the interpreter of the 1820s, red and white brides with the Mar Saba diary of 1844 ("1500 souls"), Sheikh ʿĪsā Ḥarb, the newcomers' dates, the sheikhs' cloak, the 1807 church's end, weddings, the 1902 mill and 1928 arak works, cemeteries and malaria, the 1910–12 minutes, the 1920s council, the 1924 boundary, the 1920 snow and harvest, the societies, the 1944 hospital committee and "Ramallah Federation", the author's father and wife, professional firsts, Selim Hishmeh with Stanley, the first firms in America and the 1954 roll, and the town in numbers in 1953. Conflicts are printed both ways by name: the 1898/1900 money order, the newcomers' dates, the locusts in 1914/1915, the hospital sums, the fight in 1904/1905, and the church demolished in 1951/1952. Holy Light delegation (candidate 12) skipped: already in the book.

### Round 2: the ready items, Cadora, and the Saah sidebar

David chose "Ready items" on 12 November. New paragraphs, each with its source named, are held in the `ADD72` table in `src/build_v5.py`, keyed by entry title. Numbers are those of the report *Ramallah history gaps round 2*.

- 1938: E14 Assistant Inspector W. E. Birch named (Palestine Police report 1938, s. 17(a); McDowell); E15 the laundress's house; E17 the Ramallah and al-Bīra units and their commanders (the two Ḥannā Khalafs are not merged).
- 1948: E19 Jordan from 18 May (Shalash; Cadora p. 64); E33 the air raids of May and the mayors' visit to the king; E29 to E31 the Lydda march, its dead and its witnesses; E20 the Friends schools take in refugees; E21 the Arab Refugee Congress count, 72,660, March 1949; Cadora's 1953 split (5,000 and 8,500) beside Shāhīn's; Cadora acting mayor from 1 April 1948.
- Cadora also: the 1820 feud in his telling; the municipality established 1 April 1908; the Saah builders of the 1852 church; the clans' crafts; the 1885 lanterns and the 1935 grid; Ḥannā Ibrāhīm al-Saah in Istanbul and Joseph ʿAudeh in 1895 (printed beside Shāhīn's England); the Qaddūra name; Yūsuf Jiryis al-Saah's factory, 1940.
- The Saah builders and Acre: a sidebar in "New families arrive", told as family tradition (Cadora pp. 35, 40, 146), with Buckingham (1821) and the family tree; the al-Qassīs priestly line and Ayoub al-Ṣafadī's silk robes.
- Karak: D4 and D5 and E10 (Peake's Arabic p. 351 on al-Ḥalasa and al-Ṭanāshāt, both views printed; the Ḥaddādīn entry is p. 348).
- Since 1948: D9 and D13 the Federation's founding year in each source's words (AFRP 2024–25 report: "Founded in 1952"; 1958; 1959; the Aramco World 1978 inference); D10 Decree 19 of 2021 and the Christian council head; D15 the 1967 count dated 21 September 1967 for Ramallah–Jericho (occupying power's count).
- Already in the book, so nothing added: D2 (the Latin parish registers of 1857) and E6 (Karak 57 per cent Christian in 1596).

## v71 — 11 November 2026

### Lot 3: large files read on David's PC

- **C60 closed.** The 1961 Jordanian census, Table 2.11: 8,745 Christians among 29,269 people in Ramallah and al-Bīra together (29.9 per cent); no figure for Ramallah alone.
- **C22 closed, book stands.** Ibn al-Kalbī's *Jamhara* (ed. Nājī Ḥasan, p. 615) does put the water between Zabīd and Rimaʿ. The note now gives the page and the Arabic, and says that Yāqūt reports him differently.
- **C28.** The Strehlke note is now from the page itself (p. 18): "qua vaditur" is his correction of the manuscript's "qui vacatur".
- Confirmed with no change needed: C37 (آل الشقرة, بضعة عشر رجلا), C50 (1939 in Shāhīn's Arabic), C53 (4,500 and 9,000 in both editions), the 1946 emigration figure.
- Still open: C14, C47b, the date of the 1967 census, Bertram and Luke after §79.

## v70 — 10 November 2026

### The accepted additions from the deep research (A1 to A40)

Thirty-three new paragraphs, each with its source named, appended to the entry it belongs to. They are held in the `ADD70` table in `src/build_v5.py`, keyed by entry title. Items read only in extract say so in the note.

- Chapters 1 to 5: A1 Khirbet Raddana; A2 Eusebius's two distances; A4 Abraha's repair by month; A5 after al-Mundhir; A6 Ghassān after the conquest, a name without a stated faith.
- Chapters 6 and 7: A7 and A8 the register of 1531–32 and a town with no lord; A9 the Hebron endowment at Karak; A10 the Jordanian reading of 1596 (in the A9 note); A11 "they went back and forth" (David, 10 November); A12 the second Kasābra and Ḥijāz ibn Ḥusayn; A13 the sons of Ḥadīd and Shuqayr, 1604–05; A14 the boundaries of 1565.
- Chapters 8 and 9: A15 the ʿAzzouz incident in full; A16 the local chronicle of the faction wars; A17 Jabal al-Quds; A18 the ḥōsh, the madāfa and Karm ʿAlī; A19 why 1600 to 1800 is blank; A20 the Friends' schools; A21 the town about 1875; A22 the two meanings of qaṣr; A23 the Rafeedie at al-Bīra.
- Chapter 10: A24 to A26 and A33 the revolt (1936, the months around the battle, the names of the dead, the army's word); A27 the missing men were Christian men; A28 what the town lived on; A29 women's societies, paid embroidery and dress; A30 the quarrel behind the 1946 election; A32 the priests' meeting of 30 August 1932; A37 Radio Ramallah after 1948.
- Chapters 11 and 12: A34 al-Jalazūn's first years; A35 the twin towns in 1967; A36 the mayors under occupation; A38 the lions of al-Manāra; A39 the Rāshid al-Ḥaddādīn monument; A40 refugees and the town since.
- Already in the book, so nothing added: A3 (the places of the water) and A31 (the radio opening of 1936).

## v69 — 10 November 2026

### The story check: corrections from the deep research of 10 November

David delegated the rulings ("answer the questions using a Palestinian bias from the literature with proper academic inference when needed"). Rule set: Palestinian and Arab sources decide; where two disagree, both are printed by name; Israeli authors never drive a change and are marked; inference is labelled. Numbers are those of the report *Ramallah history gaps and story check*.

**New correction boxes (8):** C11 the Maʾrib dam (620 to 680 m, sixth century BC, about a thousand years); C27 the hill before the family (first Christians to stay, not first to stay); C29 "in the registers from 1553–54"; C32 the court entry of 22 June 1565 (Ḥammūdeh: 29 June), one entry, deed shown in court; C39 three shaykhs put to death in 1834; C45 and C46 two fights in 1938 and the range of the dead; C58 Kaddoura mayor 1943–47.

**Changed in place, with the source named:** C1, C3, C4, C5, C6a–b, C8, C9, C10, C12 (Israeli-author marks: Finkelstein, Agranat-Tamir, Magen, Roll), C13, C15a–c and e, C16, C17, C19, C20, C21, C23, C24, C25, C26, C30, C33, C34, C35, C36, C37, C38, C40, C41b–c, C42, C43, C44, C47a, C48, C49, C50, C51, C52, C54, C55, C56 (the chronology test now reads 1959), C57a–b, C59, C60.

**Not changed, after checking the book's own notes:** C6c (al-Dabbāgh is the source), C7 (Ghadban 2015 is the source), C15d (already given to Pliny), C18 (Nebes 2004 is the source), C41a and C41d (the notes already cover them). C2 is a wording change only.

**Held for David or for a page still to be read:** C14, C22, C47b.

**C28 (David, 10 November: "Add a note"):** the 1186 line stays, with one note that Strehlke doubted the charter and that Ḥammūdeh and Shaheen accept it.

**After the lot 1 and lot 2 page checks:** C31 now names Abū al-Fidāʾ (“most of its inhabitants are Christians”); C53 stands, since Shāhīn's English p. 29 prints 4,500 and 9,000; C58 is confirmed by the municipality's own list; C59 reads “in the summer of 1967, just after the war” (the census date itself is still unread).

## v67 — 9 November 2026

- **Evidence halves for chapters 9, 11 and 12.** No new text. Three existing entries move from the story to the chapter's evidence half, because each one reads a source rather than tells an event:
  - chapter 9: "The twin town and the Rafeedie family" (the Rafīdiyā tradition, as Ḥammūdeh reports it, and its limits);
  - chapter 11: "Our first history, written in New York" (Kaddoura's 1954 history);
  - chapter 12: "Shāhīn closes the record" (Shāhīn's 1982 history).
- **Build:** the figure restore step now lives in the repo as `tools/restore_svg.py`. It takes the v60 drawings from git commit 9bcad59, matched by figure title, and keeps Figure 27 as drawn. Full build:
  `python build.py && python3 tools/restore_svg.py && python3 src/post_restore_fixes.py out/AFRP_The_One_Line_v5.html && python3 src/restyle.py out/AFRP_The_One_Line_v5.html`.
  Checked: on main it reproduces the published file exactly, apart from the "Last updated" date and random clip-path ids.

## v64.1 — 8 November 2026

### Twelve consistency fixes (approved by David)

1. Khirbet et-Tireh: the chapter 2 note no longer says "until the earthquake of 749"; it points to the withdrawal.
2. Ṭaybeh: 11 km everywhere (the AD 69–70 note said twelve); great-circle from al-Manāra.
3. Jifnā: about 7 km everywhere (was 6.5 km and 6.7 km in two places).
4. ʿAin Samiya: 15.5 km in text and note; the "not independently verified" caveat is resolved with published coordinates.
5. "The ridge and the plateau stay Christian": one man of a queried "Jifnā" in a contract of 1374, not "men of Jifnā" in 1391–92; "continuously Christian" now notes Schick's possible break.
6. "The city, counted to the present": prints 42,122 for 2021 (PCBS), not 43,880 for 2024.
7. Population chart caption: the 1967 dip is no longer called "emigration".
8. 1953: "local count" throughout; the Taraki note records that she calls it "a Jordanian census".
9. "Our contribution": Muslim households since 1538–39.
10. Dissard / court record: "a year earlier" replaced with "in 1561, the year before the census of 1562". "About 1815" still unchecked.
11. Riyam inscription: seven lands, not eight, lie between the Azd and Ghassān.
12. The Federation: the convention count now notes that the roster has no 2020 convention, so the sixty-third falls in 2022.

- **Figure labels:** the "Today" band now reads 42,122 people in 2021, the Jifnā distance in the Roman-road figure is "about seven kilometres", and the Christian-traces timeline shows one man of Jifnā(?) in 1374. The two labels that the SVG restore step brings back are swapped by `src/post_restore_fixes.py`, which runs after the restore and before `restyle.py`.
- **Cross-references:** two leftover "the entry above" now name the entry they mean.
- **Not changed:** the population chart still marks a 2024 projection point, because the restore step brings back the v60 drawing. Its 1967 label already says "counted under curfew".

## v64 — 8 November 2026

### One voice

All 96 entries are rewritten in the voice of `STYLE_GUIDE` (project files):
- plain, warm sentences, with "we" and "our family";
- short titles in sentence case;
- terms explained the first time they appear;
- cross-references that fit the new order.

Each story chapter opens with what was happening and ends with "What we still
don't know".

Nothing else changes. All 272 notes are unchanged, character for character.
All 41 figures, 51 photographs and source pages, the tables and the correction
boxes are kept in their entries. Points the writers thought doubtful were left
alone and listed for David in `history/rewrite_v64_review_notes.md` (project
files).

## v63 — 7 November 2026

### Story first, evidence second (structure only)

David chose option B. All 96 entries are moved and none is reworded.
- **Part One, "The Story of Ramallah":** ten chapters in date order, from the
  land before 1200 BC to the city today.
- **Part Two, "How We Know":** four sections:
  - the Ghassān story, tested;
  - the missing centuries;
  - Karak, the charts and the registers;
  - what is proven.
- **What changed besides the order:**
  - The old "What the ground says" and "And in our own line" signposts are
    dropped.
  - Chapter-head photographs and the "Where our own line stands" strips follow
    their entries. Five strips that repeated "nothing datable" have no chapter
    now.
- **Not done yet.** Some entries still say "the entry above" or "this era"
  about their old neighbours. That is fixed in the rewrite, chapter by chapter,
  following `STYLE_GUIDE` (in the project files).
- **How it works:** `_ORDER` in `src/build_v5.py` lists each chapter's
  entries by the start of their titles. The build stops if any entry is missed
  or matched twice.

## v61.2 — 7 November 2026

### The municipal election of 1946

David added a new source: the election file of the Jerusalem advocates Anton
and Hanna Atalla, Israel State Archives P-213/40 (208 scanned pages). It is on
the shelf as `1946_Ramallah_Municipal_Election_File_Atalla_ISA_P-213-40.pdf`.

- **New entry, 1946, "The town votes".** It covers:
  - the four districts by clan: Dār Jiryis, the Ḥaddāda, Dār Ibrāhīm and
    al-Shaqara;
  - the electoral committee and its timetable;
  - a register drawn from the municipal tax rolls, open to men aged 21 and over;
  - three members returned unopposed, and the Ḥaddāda poll of 15 April 1946;
  - the hearings of November and December 1946.
- **A results table** with the vote for each candidate.
- **Two pages from the source**, under "From the source": the English notice
  of 6 April 1946, and the committee's Arabic account with the result.
- **Voter lists and the family tree.** A paragraph gives the 407 names that
  can be read on the lists by house, and how many of them match the family
  tree; 117 are not in the tree yet. The review list is in the project files
  under `history/sources/1946_election/`.
- **The district 2 ballot paper** (PDF p. 142) is added as a third source page.
- **Not yet done.** The register numbers about 580 voters, but only 407 names
  can be read on the lists. The ruling, the petitioner and exhibit P.5 are not
  in the file.

## v61 — 7 November 2026

### Every figure in the family tree book's look ("Classic")

David chose the Classic option, so all 38 figures and the photographs now
match the Ramallah Family Tree book.
- **Plates.** Each figure sits on white paper between a green double rule
  above and a thin green rule below. The figure number is set in ochre beside
  a green diamond, and the source line is ochre with a thin ochre rule. The
  type is Times throughout.
- **Colours.** `src/restyle.py` runs after the build and after the atlas
  maps are restored. It maps every colour inside the SVGs onto the tree
  book's palette:
  - creams become white;
  - golds and rusts become two ochres, light for shapes and strong for text,
    so they stay distinct;
  - plum and violet become ink greys, because the tree book has no third hue;
  - water blues become a cool stone grey;
  - greens become the tree book's greens.
- **Captions.** The captions that named a colour now name the new one
  ("the ochre ring", "the thin dark band", "dashed dark rings").
- **Photographs.** Each photograph has a thin green frame, a white mat, an
  ochre "Photograph" label, an italic caption and a light warm tone.
- **Seventeen pictures from Shaheen's *Pictorial History of Ramallah, Part II*
  (2005).** David says AFRP holds the rights. Each is credited to the book
  and its page, "reproduced courtesy of the American Federation of Ramallah,
  Palestine". The web copies are in `img/shaheen/`.
  - Chapter 9: the 1186 charter in Latin, with the road *qua vaditur Ramelie*.
  - Chapter 11: the 1553–54 Bayt Jālā register with the thirty-six families.
  - Chapter 12: Shaheen's settlement map, the 1639 "Rammula" map, a Hishmeh
    portrait from the 1870s, a Harb loan agreement of 1896, and a wedding of 1900.
  - Chapter 13:
    - Mayor Elias ʿAudi's family, about 1905;
    - an Ottoman conscript, 1916;
    - a 1930 Shaheen wedding;
    - Manara Square, about 1953;
    - the Arab Women's Union in the 1960s;
    - the Union's meals for refugee children after 1967.

  David confirmed that AFRP holds the rights to every photograph in the book.
  On that basis four more were added: a weaver at his loom, about 1890–1900
  (chapter 12); Ramallah from the south, about 1910; the Friends Meeting House,
  about 1912; and a refugee school in a Ramallah church, 1949 (all chapter 13).
- **Three new figures, drawn in the new look** (`src/build_figs5.py`), for
  eras that had few or none:
  - "Six sovereigns, one people" (539–63 BC);
  - "Who ruled, and who stayed, 636–1517": the dynasties over eleven dated
    Christian traces, with 1186 picked out;
  - "Where the road stopped": a map of the march from Lydda and Ramle and the
    five camps, joined to the towns their people came from.
- **Rāshid's family.** The pencil drawing of the memorial to the first family
  of Ramallah, from the tree book's cover, now opens the book. A photograph of
  the bronze memorial opens chapter 12.
- **One fix.** The atlas plate "The district when Rome wrote it down" and its
  caption still said Ramallah was named nowhere "until 1279". v60 moved the
  first naming to 1186, so both now say 1186.
- **Pages from the sources themselves.** Eight pages and plates now sit inside
  the entries that cite them, under a "From the source" label, each with a
  translation of the lines that matter:
  - ʿAzīz Shāhīn's Arabic account of the founding, *Kashf al-niqāb* (1982),
    p. 10 → "What the family remembers";
  - the 1562 endowment register, Işık's 2015 edition p. 73, with the two
    Ramallah entries boxed (the village, and the 71 Christians) → the 1561–62
    settlement;
  - Robinson at Jifnā, 13 June 1838 → the 1834 revolt;
  - Guérin at Ramallah, 25 May 1870, in French with the Arabic name → the 1850
    church;
  - Seetzen's German of 1806 ("a considerable village, inhabited mostly by
    Greek Christians") → "How the town actually lived";
  - two plates from Grant's *Peasantry of Palestine* (1907): the walled lane
    into the town, and the Friends schools → the Grant entry;
  - the first issue of Boulos Shehadeh's *Mirʾāt al-Sharq*, 17 September 1919
    → "The people this town produced".
- **Period pictures** (downloaded on David's approval, all public domain):
  Strehlke's 1869 printing of the 1186 charter, with *qua vaditur Ramelie*
  boxed, and Vesconte's map of about 1320, both in "The name appears". Also
  the 1881 engraving of the Crusader church at al-Bīra (Magna Mahumeria), the
  1880 survey sheet showing Ramallah and al-Bīra together, and the 1881
  engraving of the al-Bīra khan (the twin-town entry). A 1919 photograph of a
  Ramallah man spinning wool opens chapter 13.

## v60 — 7 November 2026

### Front matter, the family's memory, and the actual data on 1562

**Front matter (draft for the authors).** A dedication, preface and
acknowledgements now open the book, after the title block.

**The oral traditions go in, marked as oral tradition.** There is a new entry,
"What the family remembers". It covers:
- Ṣabra's three brothers (Rāshid to Ramallah, one to Bayt Jālā, one to al-Salṭ);
- the daughter given to Haleesa, from whom the Ḥalasa descend;
- the move to Maʿīn in 1892 and "over 800 souls" by 1953;
- Kaddoura's Ṭanāsh, the purchase from the Ghazāwneh and Karm ʿAlī;
- Khalīl Abū Rayya's account of the 1953 journey to Maʿīn, in Arabic and English.

Sources: N. Shaheen, *Pictorial History II* (2005), chs. 1–3; *Qiṣṣat madīnat Rām
Allāh wa-l-Bīra*, p. 24. Dissard, *Revue Biblique* 1905, pp. 419–421, is added as the
oldest printed telling. His "about 1815" is noted as impossible for Ramallah.

**"Founded 1562" reworded to the actual data.** A FIX box sets out the order of
the records: named 1186, endowed 1279, empty farmland 1525–28, Muslim households from
1538–39, terms agreed in court 1561, counted 1562. The book now calls 1561–62 the
Christian settlement. The key-dates page and the chapter summaries follow. The
households chart showed 37 Christian households for 1562; it is corrected to the
register's 64. The stale 1186 row on the key-dates page, "pledged by a Crusader
king", is corrected to match v58.

**New documents.**
- Robinson 1838 on Bayt Jālā: Christians only, the two-year tradition, 500 taxable
  men, 60 who could read, five shaykhs.
- The 1922 census civil-condition table: Ramallah 170 widowed or divorced women
  against 92 men; 736 married women against 576 married men.

**Photographs.** One or two per chapter, fifteen in all, from the Library of
Congress Matson Collection ("no known restrictions on publication"). They are
linked from loc.gov, not copied into the repository.

**Checked and left out.** "1,500 of 6,000 natives had emigrated" is not in the
English text of Shāhīn (1982).

## v59 — 26 October 2026

### What the Wikipedia article on Ramallah pointed to, checked at the source

**1938: the town's own witness.** Khalil Totah, born in Ramallah in 1886 and head of
the Friends Boys School, kept a diary through the revolt (ed. Thomas M. Ricks,
*Turbulent Times in Palestine*, IPS and PASSIA, 2009). The 1938 entry now carries his
dates: the police station attacked on 5 September, the court and post office closed
on 9 September, the district offices' typewriters taken on 16 September, the battle
with six aircraft on 25 September, and a rebel court sitting in Ramallah in October.
Totah's 25 September and the Quaker letters' 1 October are printed side by side.
Anderson, *JPS* 47:1 (2017), pp. 45–47, is cited for the rebel courts generally.

**Electricity and the radio transmitter.** In the 1922–1944 entry: electricity in
1935 per the Ramallah Municipality (Shāhīn 1982 gives 1936, noted). The Palestine
Broadcasting Service's main transmitter was in Ramallah from March 1936 to 1948
(Stanton, *Jerusalem Quarterly* 86, pp. 101, 109–10).

**The 950 dirhams stay withdrawn, with a lead.** Wikipedia credits the twelve men and
950 dirhams to Rapoport, *Becoming Arab* (2025), p. 105. That page was not seen, and
the same sum is given for ʿAyn ʿArīk on p. 104. The note now records Rapoport's
"twenty-seven documents, all dating from the 1300s" and Müller's list of Ḥaram
documents of 706–708 AH as the place to look.

**Not taken from Wikipedia:** Kelly (2017), p. 130, which could not be seen; the PBS
"1939" date, which is wrong; and "a fourth of 6,000 natives had left by 1956", which
has no source and may be a misreading of "1946".

## v58 — 10 October 2026

### Retitled, and the October research folded in

**The book is now *The Roots of Ramallah: A History of Its People*.** It was
formerly *The One Line*. The output file name and its web address are unchanged.

**A correction to the 1186 entry, made from the charter itself.** Strehlke,
*Tabulae Ordinis Theutonici*, p. 18, no. 20: Guy de Lusignan pledges *unum casellum
nostrum … prope viam regalem, qua vaditur Ramelie*, "one hamlet of ours near the
royal road by which one goes to Ramallah." The pledged village is not named, so
earlier editions were wrong to say "the village of Ramallah becomes the hospital's
property." Ramallah is still first named here. Printed as a FIX box.

**The 1198 "Ramalei" document is withdrawn.** Rey's source is a grant to Marseilles
forged at Acre about 1220 (H. E. Mayer, *Marseilles Levantehandel und ein
akkonensisches Fälscheratelier*, 1972, pp. 1–3), as Shaheen (1992), pp. 19–20,
already reported. In the same FIX box.

**The founding count has a second witness.** The endowment register of the
district, TKGM TTd. 406 (ed. Işık, 2015), delivered in 970/1562–63, lists Ramallah
under the Hebron waqf with "71 persons at 80 akçe": the same 71 Christian entries
as the census. Bayt Jālā's 218 matches too. The edition has no facsimile, so the
word read as *deyr* is flagged as unchecked.

**Karak was already Christian in 1301.** Al-Nuwayrī, *Nihāya* XXXI, 418–419, and
al-Maqrīzī, *Sulūk*, ed. Ziyāda, I/3, 912: Karak's Christians were exempted from
the coloured turbans of 700 AH because "the people of Karak are Christians, and the
Muslims there are few." Added to the Karak 1596 entry, three centuries ahead of the
register.

**The 1850 church is built from the Byzantine church at Khirbet et-Tireh.** Guérin
(*Samarie* II, 1875) and al-Houdalieh (2016). The et-Tireh burials were reinterred
there on 4 August 2015.

**New entry, 1904 · 1908.** The Patriarchate's own 1904 count (Bertram & Luke,
1921, p. 9 n. 1): Ramallah 4,500 Orthodox, Bayt Jālā 4,340, Karak 1,600. The same
report records the Arab laity's struggle with the Greek Brotherhood after 1908.

**New entry, 1938.** The revolt reaches the town: the battle of 1 October 1938,
the British bombing, about eighty killed, from the diary of a Friends school
teacher (McDowell, *Notes from Ramallah, 1939*). The book had nothing on 1936–39.

**Adhruḥ is a Ghassanid place in the sixth century.** Shahîd (2002), II.1,
pp. 61–62, added to the al-Dabbāgh paragraph, as evidence about the region only.

254 notes (was 245). 38 figures, unchanged.

## v5.7 — 7 September 2026

### The open questions, worked through

Fourteen closed. The full state is in `docs/OPEN_QUESTIONS.md`.

**A correction to v5.6, made within a day of printing it.** Robinson & Smith
(1841, III.78–79) was read directly, and the received account of the Jifnā
deportation is wrong — including in this book's own v5.6 entry, and in the general
reference works. Robinson: *"After the rebellion of 1834, twenty-six men were
taken to Egypt and put into the public works, whence they have never returned.
Not long since, one of their two priests went to Egypt to look after them, and
died there."* They were taken for **forced labour**, not exiled; Robinson gives
**no motive and no accusation**; and **one** of the village's two priests followed
them **later**, and died there. The error is a misparse of "one of their two
priests." Printed as a FIX box.

**Why Jifnā was punished** — not a local rising. It lay in the **northern Banī
Ḥārith**, whose shaykh **Ismāʿīl Simḥān was executed by Ibrāhīm Pasha in 1834**.

**Bayt Jālā, 31 May 1834** — soldiers killed **33 Christian men and women** on
suspicion of looting, the day after Ibrāhīm re-entered Jerusalem. Rood, *JQ* 27,
whose own source is the Greek Orthodox monk Spyridon.

**The Bethlehem Muslim-quarter destruction is withdrawn** pending a page.

**The Samḥān nāḥiya question dissolved.** Banī Ḥārith was bipartite — northern
(Simḥān, Rās Karkar) and southern (Kaʿraja, Dayr Ibzīʿ) — and Banī Zayd is a
separate nāḥiya. The circulating table collapses the halves and cites Doumani
p. 35, where no such table exists. **Ramallah sat in Jabal al-Quds**, not as a
seat — so the book's "not a throne village" is now positively sourced.

**The eighth bachelor, found.** Ḥammūdeh reads the 1562 register as 63 households
+ 8 bachelors; the family's transcription reads 64 + 7. **Both total 71 Christian
entries.** The disagreement is one line, read once as a household and once as a
bachelor.

**The Federation has three founding dates because it has three foundings** — the
magazine in 1952, the constituting convention on 7 September 1959, IRS recognition
in August 1963 (EINs 38-6096448 and 38-6096449). The convention count closes on
1959, not 1958.

**Ramallah's Muslim majority, dated properly.** The 1967 census counted **6,966
Christians of 12,134 — 57 per cent.** By 1997, 32 per cent. The crossing falls in
those thirty years and cannot be dated closer: there was no census at all between
them. The 1967 count is an **Israeli state source** and the book now says so on
the page instead of routing it through a tertiary work.

**Khirbet et-Tireh's 749 abandonment is withdrawn** — al-Houdalieh's own
publication says the press "was maintained in continuous use from the Byzantine
through the late Ottoman periods." The press itself is now described: **direct
screw, four press-beds**, a crushing basin 2.1 m across, rooms above for the
owner's share.

**Al-Bīra and Ramallah counted, building by building** — Riwaq's free registry:
**381 historic buildings at Ramallah, 168 at al-Bīra**, and al-Bīra's list is
dominated by the same families Ḥammūdeh names.

**Al-Jalazūn's "inconsistent" population is a category error** — UNRWA's own page
gives 9,450 beside a density computed from 13,000. Registered refugees against
residents.

**The Rafeedie claim is downgraded to an assertion.** Ḥammūdeh's endnote on that
sentence turns out to be an aside about the 1948 refugees, not a citation.

**PCBS 2021 = 42,122** confirmed to the table and locality code; no 2024 figure is
printed, and none was extrapolated.

**Little's *Catalogue* is no longer the blocker** — McGill has put the entire 1978
photographic survey of the Ḥaram corpus on the Internet Archive, open access.

**38 figures · 223 notes.** QA clean.

## v5.6 — 7 September 2026

### A Jesus section, an al-Bīra section, and a full audit

**New: THE ROADS HE USED — and the ridge they run along.** A three-panel plate
(Figure 38) putting every Gospel place at its real coordinates against the hill
Ramallah would be founded on. The two roads from Galilee; the district inside a
day's walk; a numbered key so no label crowds the map. **Markers are graded on
the identification of the place, never on the verse.** With it, three entries:
the roads and Ephraim/eṭ-Ṭaybeh; what this ridge was actually doing in AD 30
(the Gophna toparchy, the terraces, the pilgrim traffic); and what happened to
it in 69–70, when Vespasian garrisoned **Bethel and Ephraim** — the same two
towns — and Titus held Jerusalem's surrendered priests at **Jifnā**.
The al-Bīra and al-Qubeiba pilgrim traditions are printed and graded as
traditions, in violet, dashed.

**New: THE TWIN TOWN — the Rafeedie of al-Bīra.** The Christian family that came
to al-Bīra from Rafīdiyā in the nineteenth century, on Sāmiḥ Ḥammūdeh's
authority — and the fact that **Rafīdiyā tells the same origin story this family
tells**: Ghassanid Christians, flight from al-Karak, a refused marriage. The
book prints the parallel and the objection together: Rafīdiyā already had 85
Christian households in 1596, so the tradition cannot be a literal foundation
account. **The argument offered is that it is a form** — how Palestinian
Christians of these hills remember themselves — and that a form is not a lie.
With Pringle on eight centuries of continuous habitation at al-Bīra, the 1541
court record putting Ramallah and al-Bīra men in business together twenty-one
years before the founding, and two claims the book was offered and refused.

**New: THE PEASANTS' REVOLT of 1834.** Previously a single clause. Now the
event that destroyed the throne-village shaykhs of these hills — including
ʿAbd al-Jābir Barghūthī of Dayr Ghassāna and Ismāʿīl ibn Simḥān of Rās Karkar —
and the one village of this district recorded as taking part: **Jifnā, whose
twenty-six exiles to Egypt were joined voluntarily by two of its priests.**

**New: AND WHERE THEY LIVED — the camps.** The book said Ramallah tripled in
1948 and then never said where the people went. Now: Qaddūra inside the city,
al-Amʿarī, al-Jalazūn, Qalandiyā and Dayr ʿAmmār, with origins, land tenure and
counts — and the demographic question answered in the right order, without the
sectarian frame.

### The framing audit

A full pass over the manuscript for imported framing. Findings acted on:

- The **"Christians and Christianity" volumes** were labelled a Hebrew University
  finding aid. They are the publication series of the **Staff Officer of
  Archaeology for "Judea and Samaria"** — the archaeological arm of the Israeli
  Civil Administration. The caveat now says so.
- **"Judea proper"** removed from the book's own annotation voice.
- The **Amnon Cohen** annotation described Ramallah's Christian majority as
  "demographically displaced by refugee settlement." That contradicted the book's
  own 1948 entry and split this town's Christians from the refugees. Rewritten.
- Custody language corrected: the Mandate files were **taken over in 1948**, not
  "inherited"; the ʿAin Samiya goblet is **held** in the Israel Museum, three
  years into the occupation, **rather than in the governorate it came out of**;
  the Ottoman nüfus registers were transferred to the *Mandate* government.
- Affiliations named where the book had left them as metadata: **Avni** (IAA
  Archaeology Division), the **IAA repositories**, **Judea and Samaria Research
  Studies** (Ariel University, inside a settlement), and the **Mount Gerizim**
  excavation.
- **"the Christian settlers"** — a word this book cannot use loosely — replaced.
- FamilySearch's "Ramallah, Israel" is now named as the cataloguer's geography.

### The fact-check

- **The Ḥaddādīn are no longer said to be "named 1596."** The book proves in a
  full chapter that no occurrence of the name is known before the nineteenth
  century, and the Verdict and Key Dates contradicted it. Fixed.
- **Ghassān in ʿInān 75 and ʿAbadān 1 is in western Arabia, not north-central.**
  Robin, who edited both texts, puts the tribe's centre in that period at
  Yathrib. The dam-collision argument survives in corrected form: the
  inscriptions do not put Ghassān in Syria by 250, they put it **out of Yemen**
  by 250, which is enough.
- **Every distance on every plate is now computed** from the book's stated origin
  and the site's own plotted coordinates, so a label cannot drift from its dot.
  Tell en-Naṣbeh falls from 3 km to **1.8**; eṭ-Ṭaybeh from twelve to **eleven**.
- **The founding arithmetic, from the project's own register transcription:**
  the 1562 register lists **64 Christian households and 7 unmarried men against
  10 Muslim** — not "27 families up from Bayt Jālā."
- Jabal Usays: the writer is **Ruqaym son of Maʿarrif the Awsite**, not Ibrāhīm.
- Jericho 2019–23 is **Nigro and Yasine**; Guy de Lusignan was not yet king in
  March 1186; Mirʾāt al-Sharq has **1,132** issues; the Friends Girls School was
  renamed **1925**; Callaway dug et-Tell **1964–70**; Raddana was dug **1969–74**.
- Mount Gerizim's mid-fifth-century date is **Magen's, and disputed**.
- Beeroth: al-Bīra "most likely comes from Aramaic *bīrāh*, fortress, not the
  Hebrew for wells." Six candidates, none secure.
- Transliterations unified (eṭ-Ṭaybeh; Ḥassan Nawwār; Hassenauer).

### New to the shelf

Doumani, *Rediscovering Palestine* · Taraki, *Enclave Micropolis* · the ARIJ
camp profiles for Qaddūra, al-Amʿarī, al-Jalazūn, Qalandiyā and Dayr ʿAmmār ·
PCBS 2017 · Taha on the Palestinian Department of Antiquities.

**38 figures · 219 notes · 1,844,165 bytes.** QA clean.

## v5.5 — 7 September 2026

### The Bible as a map of this district

At the author's direction: more links between scripture and hard evidence, and
all of them local.

- **New entry, Era Three: THE BIBLE IS A MAP OF THIS DISTRICT — and Palestinian
  villagers are why it can be read.** Nobody found the biblical places by reading
  the Bible. Robinson and Eli Smith found them in 1838 by walking into Palestinian
  villages and asking what people called home, and the answers were the ancient
  names carried in Arabic for three thousand years. *ʿAin Shams is Beth Shemesh.
  ʿĀqir is Ekron. Beitin is Bethel. Seilūn is Shiloh. Mukhmās is Michmash.*
  Closing argument: **a replaced people forgets the names.**
- **New plate: every biblical place within a day's walk**, with the Arabic village
  it survived as, the scripture, the excavation, and a grade for **the
  identification** — not for the scripture. Nine places, the furthest nineteen
  kilometres out.
- **al-Jib / Gibeon.** Pritchard, 1956–59, found **more than sixty jar handles
  inscribed גבען — Gibeon**, in 8th–7th-century Hebrew script. The site says its
  own name, six kilometres from Ramallah. Graded **NAMED ON SITE**.
- **et-Tell / Ai**, printed as gladly as the rest: Hebrew *ha-ʿAi* means **"the
  ruin,"** and the ground agrees — Early Bronze town destroyed c. 2400 BC, empty
  a thousand years, then an Iron I village on the abandoned mound. Dug by
  Marquet-Krause, Callaway and **Hani Nur el-Din of al-Quds University**.
- **al-Bīra / Beeroth** included and openly graded **CONTESTED** — Joshua 9:17,
  Ezra 2:25, Nehemiah 7:29, with the rival candidates acknowledged.

### The scripture thread, run through the other eras

- **Scripture on the Iron Age map** — each site now carries its biblical name and
  one verse: Beitin (Gen 28:10–19), al-Jib (Josh 9–10), Khirbet Seilūn (1 Sam 1–4),
  Tell en-Naṣbeh (1 Sam 10:17–24), et-Tell (Josh 7–8).
- **Jericho** — noted that the same mound carries the Jericho of Joshua 6, near the
  *top* of it, some eight thousand years above the tower this entry is about. The
  book takes no position on the conquest debate and says so.
- **Moab** — the **Mesha Stele and 2 Kings 3 are the same war from opposite
  sides**, naming the same king. Two accounts of one campaign, each the enemy's
  version of the other. The stele also carries the earliest occurrence of the
  divine name outside the Bible.
- **Mount Gerizim** — **John 4:20** added: *"our fathers worshipped in this
  mountain."* The dispute the verse records is the one the archaeology dates.

**37 figures · 187 notes · 1,765,492 bytes.** QA clean.

## v5.4 — 7 September 2026

### Who was on this ridge in 1000 BC — a new entry and two new plates

Answering a reader's question: *were the Israelites here, and were they in
Ramallah?* The second half is easy — **Ramallah did not exist**, and would not
for another two and a half thousand years. The first half is the more
interesting one, and it is now answered from survey data rather than assertion.

- **New entry, Era Three: WHO WAS ON THIS RIDGE — the highlands fill up, and
  nobody arrives.** The central hill country goes from about **25 settlements to
  about 250** between 1200 and 1000 BC, and from a scatter to roughly **45,000
  people** — with no matching emptying-out anywhere a migration could have come
  from.
- **New plate: the highlands fill up.** One dot per settlement, Late Bronze
  against Iron I, with the three things the surveys do *not* find: no destruction
  horizon, no new pottery tradition, no arrival visible anywhere else.
- **New plate: the ridge in the Iron Age.** Every excavated site within a
  morning's walk, at real coordinates, with **Ramallah drawn as an empty ring**.
  **Khirbet Raddana lies inside al-Bīra** — a village of the 12th–11th centuries
  BC on the town's doorstep, dug in the 1960s and since built over.
- **Merneptah, 1208 BC:** the first appearance of the name *Israel* is written
  with the Egyptian determinative for **a people**, not a land — a group living
  in this country, among the people of this country.

The framing is the book's existing thesis extended: Canaanite, Israelite,
Judaean, Christian, Muslim, Palestinian are **names taken by a largely continuous
population**, not peoples replacing one another.

### Withdrawn before publication — the passion entry

An entry on the crucifixion was drafted for Era Six and **removed at the author's
direction before it was ever pushed**. It was proposed and framed by the
assistant, not asked for, and it placed an interpretive correction inside a
passion narrative in a Palestinian Christian family history. That was an
overreach on a matter of reading rather than of fact. The book's existing Gospels
entry is untouched; nothing about the passion has been added, altered or removed
from what the fourth edition carried.

**36 figures · 181 notes · 1,738,007 bytes.**

## v5.3 — 21 August 2026

### The Ḥaram al-Sharīf corpus, searched — and a claim of ours corrected

The 1390s Jerusalem corpus was the one place that might have put a named person
from this ridge inside the 931-year void. It was searched. **Result: nothing of
ours in the published part**, and one of this book's own claims turned out to be
an over-reading.

**The microfilm route is dead for now.** McGill's four rolls are open on
archive.org and the OCR is stroke-noise: in **310,000 characters** of recognised
Arabic from a Jerusalem religious archive, القدس، الحرم، الشريف and قرية occur
**zero times** and محمد occurs **once**. The commonest strings the software
produced are ااا and الا.

**So the published catalogue was searched instead** — Aljoumani, Bhalloo &
Hirschler (2024), which a reader can check. Across the whole of it the villages
of this ridge appear **twice**: a cotton debt of 1374 whose place-name is a
queried reading, and a **1914** letter about the imam of Silwād.

### New entry — ONE CHRISTIAN, ONE DEBT

Era Nine. **7 Ṣafar 776 / late July 1374**: *Niʿma ibn Bishāra al-Naṣrānī*, "the
Christian," buys cotton on credit from the provisioner *Ḥājj ʿUmar ibn Muḥammad
ibn ʿUmar al-ʿAllāf* — 218 dirhams at six dirhams a week, two witnesses, the whole
instrument later struck through, which is how a debt is marked paid. Text #922/4.

The entry prints the negative search in full, so nobody runs it twice.

### A correction, in a FIX box

Earlier editions listed **"men of Jifnā in the Ḥaram registers in 1374"** among
the dated records inside the blank. Two errors: it is **one man, not men**, and
the village is **a queried reading** — the scribe's <span dir="rtl">جفنا الجوز؟</span>,
which the catalogue's index keeps separate from Jifnā north of Ramallah. The
document is kept and demoted: evidence about the century, not about this district.
The claim is corrected in both places it appeared.

### Also

- `OPEN_QUESTIONS.md` §1 (Ankara) **closed on paper**: the eighty named heads of
  1596–97 are printed in al-Furqān volume 6. What remains is buying it.
- New §4b records the Ḥaram search and what would change the result — Little's
  catalogue index (print only) and the CALD database.

## v5.2 — 21 August 2026

### The two strands, made visible

Every era braided two stories — this ridge, and the family's claimed line through
Arabia and Syria — without telling the reader which was which. The `sect()`
waymarks already existed but covered only nine of fourteen chapters. They are now
systematic: **What the ground says** and **And in our own line** in every era, and
from Era Eleven a single merged waymark, *The ground and the line, together*,
because after 1562 there is only one story.

### Era Seven reordered, and a contradiction printed

The chapter ran 324 → 473 → 528 → back to 455 → forward to 563 → back to 543.
Worse, the FIX box inside THE DAM BREAKS ended by pointing at "the next entries,"
which were sixty lines earlier. The line strand now runs **455 → 473 → 528 → 543
→ 563**, with the dateless sovereignty essay last, and Amorkesos moved out of the
land strand where he did not belong.

### New entry — THE DAM CANNOT HAVE SENT THEM NORTH

The book established, from ʿInān 75 and ʿAbadān 1, that Ghassān was a named
people in north-central Arabia by **c. 250**. The dam's first dated breach is
**455**. Both were in print and had never been set side by side. The new entry
does it, tests three ways out, and keeps the third: **the dam is not the cause,
it is the memory** — the dispersal was a drift of centuries, and what the dam
supplied was a date and an image. The migration survives; the mechanism does not.
Printed with a FIX box correcting this book's own previous correction.

### New entry — Riyam 2006-17, twelve lands in the order he crossed them

A third inscription, published 2016 and unknown to earlier editions. A Sabaean
envoy is sent north, comes home, and has the road carved into a dedication to
Taʾlab Riyām: **Asd, Nizār, Tanūkh, Liḥyān, Tadmur, Nabaṭ, Rūmān, Lakhm, Ghassān,
Maʿadd, Ṭayyiʾ, Khaṣaṣat**. New plate. The Azd are stop one; **Ghassān is stop
nine**. The caution is printed too: the list may be a register of lands reached
rather than an ordered march, and the dating is palaeographic.

### New entry — Arce on the limes Arabicus

Qaṣr al-Ḥallābāt: a Roman fort of the *limes* rebuilt as a Ghassanid and monastic
complex and again as an Umayyad palace, three regimes in one set of walls with no
destruction layer. Carries the historiographical point too — the Ghassanid
century fell between classical and Islamic archaeology and nobody dug it. **A gap
in a record is not always an absence in the world.**

### New entry — Walmsley on Pella, Jarash and ʿAmmān

Occupation, markets and church repair running straight through 636. Removes the
objection that the plateau was empty when the tradition puts our people on it —
without pretending it finds anybody of ours.

### Also

- Ghadban (2015) and Aljoumani & Hirschler (2023) are now named files, not just
  citations. The void entry gains **Burhān al-Dīn** — a middling Jerusalem
  scholar of the 1390s whose library survives item by item, a day's walk from
  this ridge and in the exact century our line is silent.

## v5.1 — 21 August 2026

### Ramallah's own people, told through their own scholarship

Three additions, all answering the standing instruction to tell the story through
the people of this place rather than through the people who studied them.

- **A new entry: THE TERRACES.** The staircase hillsides and the corbelled huts
  standing in them, with the count al-Houdalieh and Ghadban made in 2013 — **167
  watchtowers over some 3,000 dunums** in al-Tireh quarter and ʿAin Qinia village
  (*IJAH* 7:5, 509–35). New **Figure: the terraces in section**, with the cutaway
  of a corbelled roof and the three watch seasons of the year. The entry carries
  **no date**, because Ghadban says plainly there is no evidence for when
  Palestinian dry-stone building begins, and a wall that is repaired every year
  has no stratigraphy. It also carries the loss: about **87 per cent** of the
  walls partially collapsed.
- **Jericho re-attributed.** The entry named only Sellin and Watzinger, Garstang,
  Kenyon and Bar-Yosef. Since **1997** the mound has been dug by a joint expedition
  of the **Palestinian Department of Antiquities and Cultural Heritage** and Rome
  «La Sapienza», **Hamdan Taha** and **Lorenzo Nigro** directing, still running
  through the 2019–2023 seasons; their Early Bronze sequence is now the one the
  book follows, and the 2023 UNESCO nomination is named as the Palestinian
  document it is. Printed as a **FIX box**: a correction of attribution, not of
  fact. Kenyon keeps the tower.
- **The Amarna letters rewritten as a labour file.** **EA 365** (Louvre AO 7098)
  quoted in full — Biridiya of Megiddo complaining that he alone furnishes the
  corvée for the fields of Shunama — with the word *massu*, the same *mas* the
  Hebrew Bible uses. The entry says outright that the letter is not about this
  ridge, and quotes it anyway for what it proves about every document in the book:
  *the archive names the mayors; the corvée is everybody else.*

Also: the Philistine arrival is now described as **southern-European-related**
ancestry of unpinned source in the Canaanite entry too, matching the correction
already made in the Iron Age entry.

## v5 — 19 August 2026

### The line recounted at sixty-six

The chart's generation 35 draws 931 years as a single row. At thirty years to a
generation that stretch is **thirty-one** generations, so the line from Adam to
Rāshid is **sixty-six, not thirty-six** — thirty-six of them named, thirty with no
name at all — and about eighteen more to this morning, eighty-four in all. The
ladder in every era strip is drawn on that count and runs the whole way.

Generation **65 is Ṣaqr**, Rāshid's father on the Karak side, drawn in a broken
outline: named by the tradition, named by nobody's clerk. The Mogannam chart's
alternative — Rāshid bin ʿĪsā bin ʿIyād bin Ḍahdūḥa — is printed beside it and
would fill 63–65 instead. Either way the count is sixty-six.

### Two documents that were on our own shelf

- **Ramallah is named in 1186**, not 1279: Guy de Lusignan pledged the village
  against a debt to the German hospital in Jerusalem on 7 March 1186, and Rey
  found *Ramalei* in a manuscript of 1198.
- **1 April 1561** — six men "all of them from the village of Ramallah" swore
  before the qāḍī of Jerusalem to plough this hill and no other until all of it
  was under crop, and the court divided Ramallah in thirds. Three of them are
  Christians this book already tracks through the registers, and one carries the
  road in his own name: Ghunaym bin Sālim **al-Kasbūrī**.

Both from Ḥammūdeh (2014), which this project had been citing for its register
tables and had not read to the end.

### The registers, name by name

John Mogannam's transliterations of Registers 289 and 516 — **109 households and 8
bachelors** — encoded in `src/build_defters.py` and exported to
`data/AFRP_Register_Names_1553_1562.csv`.

**Nineteen of the thirty-six households at Bayt Jālā in 1553 appear again at
Ramallah in 1562 under the same name and the same father.** Not one of the
sixty-three Christian household heads is named Rāshid, and not one is the son of a
Rāshid — which is what it should look like if the movers were his grandchildren.

### The Karak wheel, cited and read properly

Sourced to **Munther Haddadin, دولة الغساسنة؛ أصيلها ورحيلها, Amman: دار ورد
الأردنية, 2024**, plate 84. Two earlier editions reported that no such book
existed and went after the wrong one; that false trail is retracted at full size.
"Warda Books" is دار ورد, the year was one out, and the title was translated
loosely.

Read outward from the hub, the wheel agrees with Ramallah on four points: Ṣabra is
Rāshid's **brother**; the five sons are **Ḥaddād, Ibrāhīm, Jiryis, Shuqayr,
Ḥasan**; the destination is written under his name as رام الله; and his branch
stops there. A previous reading of this book — that the wheel's inner ring held
Rāshid's peers — was this book misreading a chart, and is withdrawn in full.

### Fact-check

Six adversarial passes over the whole book. About fifty corrections, including:
sijill 48 **p. 88** and 29 June 1565; the Ḥaram corpus is the **1390s**;
al-Mundhir arrested **581**; Maʾrib's first dated breach **455**; Jericho **23
km**; Jifnā **seven kilometres due north**; the Sidon Crusader pit held **nine**
men, of whom two were part-European, and the negative result is Lebanese; the
Philistine genome shows **southern-European-related** ancestry, not "Aegean"; the
Shuqba Nubian Levallois association was **rebutted in the same journal in 2022**;
Grant's book is **255 pp.**; the Friends Meetinghouse is **1910**; Miriam Karam
was **fifteen, in 1867**, and stopped **Eli and Sybil** Jones.

Withdrawn for want of a folio: the "twelve fellāḥīn and 950 dirhams" of the Ḥaram
corpus, and the surveyed boundaries, now printed unattributed.

The verdict is de-overstated: **the dynasty this family claims** is named in
contemporary sources; the family's descent from it is not, and the book no longer
implies otherwise.

### The story of Ramallah's people

Miriam Karam now opens the missions century instead of closing it. Dr Philip Asʿad
Maʿlūf — who covered the district alone for twenty-five years, pulled the
twelve-year-old ʿAzīz Shāhīn through typhoid, and died of the typhus he was
treating — gets the headline. Nahda, founded by Ramallah women in 1924, leads.
Khaleel Totah argues Palestine's case for thirty years instead of raising money
for an auditorium. Rabin signed the Lydda order at 13:30 on 12 July 1948. The 1967
count was taken under curfew, and everyone who was abroad lost the right to come
home. Ramallah did not become a capital by accident.

And the family name has a Palestinian and Jordanian literature this book was not
using: **الحدادين is *the blacksmiths***, and Hind Abū al-Shaʿr shows Christian
families of Transjordan specialised in the trade and carry the name still. A trade
name is not a lesser origin than a dynasty. It is a better-documented one.

### Title page

**David Saah, PhD · John Mogannam**, with a credit line for the genealogical
compilation. John's chart stops being an outside source this book audits and
becomes the co-authors' own prior work — which makes the method stricter, not
softer.

## v74 (12 Nov 2026)
- 1706 school grant: Patriarchate documents (Analekta II pp. 307–311, 376–380) quoted; paid yearly, Shāhīn/Cadora say monthly; 1709 school list added.
