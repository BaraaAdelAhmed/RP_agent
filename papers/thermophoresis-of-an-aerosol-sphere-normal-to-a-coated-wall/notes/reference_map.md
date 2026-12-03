# Reference map: manuscript numbering -> references.bib keys

All entries were added with `python3 scripts/rp.py addref` (never by hand). The discrepancy column lists differences between
the manuscript's citation and the official metadata (Crossref for DOIs, OpenAlex for W-IDs).

| # | \cite key | identifier used | discrepancy (manuscript vs official record) |
|---|-----------|-----------------|---------------------------------------------|
| 1 | NOT FOUND | none | No record of the Waldmann & Schmitt chapter in Crossref or OpenAlex. Only reviews of the book (C. N. Davies, ed., *Aerosol Science*, Academic Press 1966) exist, e.g. Science 10.1126/science.157.3796.1548.b, and those reviews are not the cited work. Needs a manual @incollection entry if the authors allow one. |
| 2 | derjaguin1976measurement | 10.1016/0021-9797(76)90224-1 | Official title has the typo "thermophoreses velocity" where the manuscript has "thermophoresis velocity". Authors, year, vol. 57 and pp. 451-461 match. A 1993 reprint exists (Prog. Surf. Sci. 43:321, 10.1016/0079-6816(93)90043-U), which was not used. |
| 3 | friedlander1977smoke | OpenAlex W3099569118 | No DOI. OpenAlex calls it a "book-chapter" in "New York eBooks". The full title has the subtitle "Fundamentals of aerosol behavior". The publisher (Wiley) is not in the record. The bib entry is a @misc built from OpenAlex. |
| 4 | chen1995axisymmetric | 10.1016/0021-8502(94)00123-G | The DOI given before (…(95)00002-H) was wrong. The correct DOI is (94)00123-G. Authors, title, year, vol. 26 and pp. 429-444 match. |
| 5 | keh2005photophoresis | (already present) | — |
| 6 | maxwell1879stresses | 10.1098/rstl.1879.0067 | The official title starts with "VII.". Crossref puts 170 in `number` instead of `volume`, so the bib has no volume field. Pages 231-256 and year 1879 match. |
| 7 | kennard1938kinetic | OpenAlex W1497489027 | No DOI. The full title is "Kinetic theory of gases, with an introduction to statistical mechanics". The record gives the author as "Earle H. Kennard" and has no publisher. The entry is a @misc. |
| 8 | keh2006thermophoresis | (already present) | — |
| 9 | talbot1980thermophoresis | 10.1017/S0022112080001905 | None |
| 10 | guha2014effect | 10.1016/j.jaerosci.2014.06.005 | None. The official title is the same as the manuscript's. |
| 11 | park2018parametric | (already present) | — |
| 12 | hoard2008diesel | (already present) | — |
| 13 | lance2009direct | 10.4271/2009-01-1461 | None. Crossref files it as @inproceedings (SAE Technical Paper Series) with volume "1". |
| 14 | epstein1929zur | 10.1007/BF01338485 | None |
| 15 | schadt1961thermal | 10.1021/j100827a006 | The official title is in capitals with a footnote marker ("THERMAL FORCES ON AEROSOL PARTICLES<sup>1</sup>"). The wording matches. |
| 16 | brock1962theory | 10.1016/0095-8522(62)90051-X | The DOI given before (0021-9797(62)90016-2) was wrong. The journal is J. Colloid Sci. (ISSN 0095-8522). Vol. 17, pp. 768-780 and 1962 match. |
| 17 | loyalka1990slip | 10.1016/0378-4371(90)90252-N | None |
| 18 | cercignani2000rarefied | OpenAlex W1546248163 | No DOI. The record title is only "Rarefied Gas Dynamics", without the subtitle "From Basic Concepts to Actual Calculations". It has no publisher (it comes from the Politecnico di Milano repository) and is a @misc. Author and year 2000 match. |
| 19 | sone2002kinetic | 10.1007/978-1-4612-0061-1 | None. The publisher is Birkhäuser Boston. |
| 20 | young2011thermophoresis | 10.1080/02786826.2011.569777 | None |
| 21 | sagot2013thermophoresis | 10.1016/j.jaerosci.2013.06.007 | None |
| 22 | dwyer1967thirteen | 10.1063/1.1762250 | None |
| 23 | sone1972flow | 10.1063/1.1694102 | None. A separate paper with nearly the same title exists, Sone, J. Phys. Soc. Jpn. 33:232 (1972); it was not used. |
| 24 | li2010thermophoresis | 10.1080/02786826.2010.510493 | None |
| 25 | chang2012effects | 10.1016/j.jaerosci.2012.03.006 | None |
| 26 | chang2010thermophoretic | 10.1016/j.jaerosci.2009.10.004 | None |
| 27 | chang2010thermophoresis | 10.1063/1.3518466 | Crossref has no article number, so the bib has no pages field. The manuscript's 113305 is correct for Phys. Fluids 22(11). |
| 28 | hsieh2012thermophoresis | 10.1080/02786826.2011.631955 | None |
| 29 | wu2015thermophoresis | 10.1063/1.4923198 | Crossref has no article number, so the bib has no pages field (the manuscript gives 251605). The subtitle is capitalised "An inverse size effect". |
| 30 | mackowski1989photophoresis | 10.1016/0017-9310(89)90233-0 | None |
| 31 | reed1975particle | 10.1016/0021-8502(75)90023-3 | None |
| 32 | stimson1926motion | 10.1098/rspa.1926.0053 | None |
| 33 | keh2003thermophoresis | 10.1002/aic.690490906 | The official author order is Keh, H. J., then Chen, P. Y., which is the manuscript's order. The other order (Chen & Keh) is wrong. Vol. 49, pp. 2283-2299, 2003 match. |
| 34 | keh1998boundary | 10.1016/S0009-2509(98)00066-9 | None |
| 35 | li2017thermophoresis | 10.1016/j.jaerosci.2017.07.017 | None |
| 36 | keh1995particle | 10.1016/0009-2509(95)00181-4 | None |
| 37 | wang2010boundary | 10.1016/j.jaerosci.2010.05.002 | None |
| 38 | obrien1968form | 10.1002/aic.690140610 | None. The official title has lower-case "stokes". |
| 39 | gluckman1971new | 10.1017/S0022112071002854 | None |
| 40 | ganatos1980strong | 10.1017/S0022112080000870 | Author order differs. The official order is Ganatos, Weinbaum, Pfeffer; the manuscript has Ganatos, Pfeffer, Weinbaum. Part 2 (10.1017/S0022112080000882) does use Ganatos, Pfeffer, Weinbaum. Title, vol. 99 and pp. 739-753 match Part 1. |
| 41 | chen1995slip | 10.1006/jcis.1995.1151 | None. The key was set by hand to avoid a clash with chen1995axisymmetric (Ref 4). |
| 42 | NOT ADDED | DOI 10.6967/jcice.200301.0123 (OpenAlex W2311975495) | The record exists and matches: Po-Yuan Chen & Huan Jang Keh, J. Chin. Inst. Chem. Eng. 34:123, 2003. `addref` fails because doi.org returns no BibTeX for this Airiti DOI, and the W-ID resolves to the same DOI. Needs a manual entry or a tool fix. |
| 43 | chang2006slow | 10.1016/j.jfluidstructs.2006.02.006 | The manuscript gives only the first page. The official pages are 647-661. |
| 44 | keh1988electrophoresis | 10.1017/S0022112088003039 | The manuscript gives only the first page. The official pages are 377-390. |
| 45 | keh1996electrophoresis | 10.1002/aic.690420520 | The manuscript gives only the first page. The official pages are 1397-1406. |
| 46 | chen2005diffusiophoresis | 10.1016/j.jcis.2005.01.026 | The manuscript gives only the first page. The official pages are 774-791. |
| 47 | chang2008diffusiophoresis | 10.1016/j.jcis.2008.03.017 | The manuscript gives only the first page. The official pages are 634-653. |
| 48 | keh2008diffusiophoresis | 10.1016/j.ces.2007.11.017 | None |
| 49 | keh2002thermocapillary | 10.1016/S0301-9322(02)00018-6 | None |
| 50 | chang2006thermocapillary | 10.1016/j.ces.2006.03.034 | None |
| 51 | happel1983low | 10.1007/978-94-009-8352-6 | The full title adds the subtitle "with special applications to particulate media". The record names the publisher as Springer Netherlands; the manuscript has Martinus Nijhoff, its imprint at the time. |

Extra entry, not in the numbered list: chen1999thermophoretic (already present).

Not in references.bib: Ref 1 (no record found) and Ref 42 (record found but `addref` cannot fetch BibTeX for it).
