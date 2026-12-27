# Jackipedia archive review, 27 December 2026

## Public release verified on 27 December 2026

[Jackipedia](https://jackipedia.agentschool.io/) served the restored 132-entry edition over HTTPS following a successful production rollout. The source branch was `master` at [7cb5d037](https://github.com/thejackluo/jackipedia/commit/7cb5d0373fd27d4c1085f6441423251b5538ff20). The deployment started at 18:27:17 UTC and completed in 27 seconds. This record is a later documentation change. The release required no changes to DNS, domain settings, private services or the portfolio.

| Live check | Result |
| --- | --- |
| Home | 132 articles and a loaded featured photograph |
| [Search for Goodreads](https://jackipedia.agentschool.io/search.html?q=Goodreads) | Four results, with the restored shelf first |
| [Reading list](https://jackipedia.agentschool.io/wiki/concepts/reading-list.html#p-distinction) | The backlink from Goodreads landed on the cited sentence |
| [Miami](https://jackipedia.agentschool.io/wiki/history/miami.html) | All seven images loaded and the photograph viewer opened |
| [The Three-Body Problem](https://jackipedia.agentschool.io/wiki/books/three-body-problem.zh.html) | Chinese summary with a return link to English |
| Privacy | A held record returned only the exclusion notice and a link home |

The starting point was [the illustrated edition](https://github.com/thejackluo/jackipedia/tree/a2180ac76919ab5dd3fe01ebc9248e8cc8dece96). This pass covers every English source outside that edition’s catalog. The [earlier snapshot](https://github.com/thejackluo/jackipedia/tree/fa98f84c43f6a3a3fbab5e928d409234453bb7da) contains 134 English paths and ten translation paths. The first editorial pass kept 61 of those English paths in the catalog and added 16. The 73 remaining paths are accounted for below.

| Measure | Illustrated | Restored |
| --- | ---: | ---: |
| English entries, including section indexes | 77 | 132 |
| Chinese and Japanese summaries | 7 | 7 |
| Passages with references | 476 | 911 |
| Contextual links back to passages | 286 | 448 |
| Verbatim excerpts | 9 | 36 |
| Image placements | 17 | 40 |
| Image paths in the build | 13 | 34 |
| Redirects | 15 | 0 |
| Content-free noindex pages | 64 | 24 |

## What changed

All 73 original Markdown files remain intact. The 55 reviewed public versions live under [reviewed](reviewed). The catalog includes 116 paths from the original edition and the 16 additions. Twelve sources remain outside the site for privacy and six for want of text. The other six noindex pages cover three old URLs and three older translation routes. Each of the fifteen former redirects now leads to its own article.

A restored entry may differ substantially from the source. Quoted blocks preserve exact wording. Surrounding prose distinguishes observation, interpretation and claims supported by an external source. Some topics survive only in the earlier wiki. Their archival references do not independently verify the account. A public essay takes priority over an editor’s guess about a trip, a name or a date. Several entries use a short scene, a photograph or a public project in place of a personal record. The legacy URL remains stable even when its title was wrong.

The 34 paths represent 33 distinct image files by content. The original archive recorded 131 placements at 111 paths, including broken and mislabeled files. No original assets changed. Three candidates labeled as Kindle captures showed other subjects. Keep them out of the reading gallery. A filename alone cannot establish the location, subject or privacy of a photograph.

## Review record

Numbers match [review-73.json](review-73.json), which also records a digest of each original source. The public build never includes that file. Held people are unnamed here. A future editor can locate the source by number in the repository. These decisions describe this revision.

| ID | Article or status | Editorial decision and next evidence |
| ---: | --- | --- |
| 1 | [Goodreads and the read shelf](reviewed/books/goodreads.md) | Keep the individual reviews and distinguish the read shelf from the unfinished reading list. Check conflicting ratings against the original reviews. |
| 2 | [Agent X and the AgentDex launch](reviewed/concepts/agent-x-launch.md) | Separate the March and April release plans from the AgentDex product record. Add a dated release artifact if one surfaces. |
| 3 | [Burning Man and Black Rock City](reviewed/concepts/burning-man.md) | Explain the street clock and gifting through public sources. Leave attendance unclaimed. |
| 4 | [DeSo and the social graph](reviewed/concepts/deso.md) | Describe how the social graph works. Drop the growth figure with no denominator. |
| 5 | [ENTP and the Myers-Briggs framework](reviewed/concepts/entp-mbti.md) | Explain the preference pairs. Omit individual assessment results. |
| 6 | [Idea Vault](reviewed/concepts/idea-vault.md) | Describe how an idea becomes an experiment. Keep unpublished proposals out of examples. |
| 7 | [Investor pitch mechanics](reviewed/concepts/investor-pitch-mechanics.md) | Illustrate the mechanics of a pitch without identifying private fundraising conversations. |
| 8 | [Jotion](reviewed/concepts/jotion.md) | Explain the fields and organization of the archive. Keep the records themselves out. |
| 9 | [OpenClaw in the news](reviewed/concepts/openclaw-news.md) | Trace the name change and foundation announcement using dated sources. Keep personal profiles out. |
| 10 | [OpenClaw](reviewed/concepts/openclaw.md) | Distinguish skills from tools. Leave out personal host configuration. |
| 11 | [Prod](reviewed/concepts/prod-so.md) | Use the organization’s own description of its nonprofit work. Avoid an unsupported affiliation. |
| 12 | [Reading list](reviewed/concepts/reading-list.md) | Retain the distinction between reading now and finishing a book. Cross-link the Goodreads shelf. |
| 13 | [Y Combinator](reviewed/concepts/y-combinator.md) | Correct the program description using YC’s public documentation. Remove inferred alumni status and unofficial rankings. |
| 14 | [Z Fellows](reviewed/concepts/z-fellows.md) | Use the program description for mentorship. Omit unverified equity terms. |
| 15 | [Cloud Code Hierarchy and the portal city](reviewed/dreams/cloud-code-hierarchy.md) | Restore the portal city as a fictional setting. Avoid interpretations of the author’s personal life. |
| 16 | [Great America](reviewed/dreams/great-america.md) | Keep the queue scene and its changing geography. |
| 17 | [Dream writing](reviewed/dreams/index.md) | Lead with published dream essays and organize the scenes by recurring motif. |
| 18 | [Japanese Stores and the Phantom Friends](reviewed/dreams/japanese-stores-phantom-friends.md) | Preserve the sequence of shops. Keep the figures anonymous. |
| 19 | Held for privacy | Keep the private exchange off the site. Revisit only with an independently publishable text. |
| 20 | [Roguelike Card Game](reviewed/dreams/roguelike-card-game.md) | Retain the puzzle of learning a card game while playing it. |
| 21 | [Vending Machine](reviewed/dreams/vending-machine-2023.md) | Identify the early vending machine motif without attaching later scenes to it. |
| 22 | [Vending Machine Dreams](reviewed/dreams/vending-machine-dreams.md) | Use the published essay to distinguish its three scenes from the earlier fragment. |
| 23 | [Brazilian jiu-jitsu](reviewed/fitness/brazilian-jiu-jitsu.md) | Explain positions and practice. A plan alone cannot establish attendance. |
| 24 | [Movement and practice](reviewed/fitness/index.md) | Rebuild the index around movement and practice. Exclude health records. |
| 25 | [The 2021 running project](reviewed/fitness/running-project-2021.md) | Keep the lap squares and distance calculation. Remove identifying routes and body measurements. |
| 26 | Held for privacy | Keep longitudinal personal health records private. A separate public training essay could be reviewed independently. |
| 27 | [ChatGPT and independent study](reviewed/history/chatgpt-senior-year.md) | Ground the study account in the documented ChatGPT release chronology. Remove the unsupported school-year claim. |
| 28 | [China in photographs and writing](reviewed/history/china.md) | Anchor the entry in the West Bund photograph and published writing. Exclude family background. |
| 29 | [Cupertino and the early bicycle projects](reviewed/history/cupertino-high-school.md) | Use the public e-bike account. Keep school records out. |
| 30 | [Frontier GoWild](reviewed/history/frontier-gowild.md) | Explain the difference between confirming a booking and standby. Remove account information. |
| 31 | [Internapalooza](reviewed/history/internapalooza.md) | Describe the organizers’ event format. Do not infer personal meetings from the program. |
| 32 | [Japan in December 2024](reviewed/history/japan-trip-2024.md) | Use the December photographs of sweets and Dotonbori. Omit private travel logs. |
| 33 | [Miami](reviewed/history/miami.md) | Retain the street, table and shoreline views. Avoid precise locations inferred from images. |
| 34 | [The Philmont trek of 2019](reviewed/history/philmont-2019.md) | Use the published distance and duration of the trek. Discard the unsupported longer estimate. |
| 35 | [The Facebook bike trip](reviewed/history/salem-bike-trip.md) | Use the published Facebook ride. The legacy path alone does not establish a journey to Salem. |
| 36 | [Travel photographs and field notes](reviewed/history/travel.md) | Organize the photographs as field notes. Omit individual flight records. |
| 37 | [TreeHacks 2025](reviewed/history/treehacks-2025.md) | Correct the weekend dates using the organizer’s calendar. |
| 38 | [Vienna](reviewed/history/vienna-austria.md) | Connect the choir account to public cultural sites. Drop the inferred flight itinerary. |
| 39 | [WeWork and the portable office](reviewed/history/wework-nomadic-period.md) | Retain the account of working in different places. Avoid invented membership dates. |
| 40 | [Cave diving](reviewed/interests/cave-diving.md) | Explain the overhead environment. Leave out disputed depths and instructional claims. |
| 41 | [Food traditions of North Korea](reviewed/interests/north-korea-food.md) | Ground both food traditions in UNESCO descriptions. |
| 42 | [Omegle](reviewed/interests/omegle.md) | Describe anonymous pairing and why the service faced criticism. |
| 43 | [SoundCloud catalog](reviewed/interests/soundcloud.md) | Restore the track catalog and give the recording article a separate purpose. |
| 44 | [Tuvalu](reviewed/interests/tuvalu.md) | Use the census and treaty texts. Distinguish population counts from legal commitments. |
| 45 | [A history of Wikipedia contributions](reviewed/interests/wikipedia-contributions.md) | Explain what a revision log shows. Avoid totals that cannot be reproduced. |
| 46 | Held for privacy | Private relationship notes lack a public role to document. Reconsider with a public credit. |
| 47 | Held for privacy | A single collaboration note gives insufficient grounds for a profile. Seek a published project credit. |
| 48 | [People and project credits](reviewed/people/index.md) | Replace a directory of personal relationships with published project credits. |
| 49 | Held for privacy | Private advice is the only substantive material. Look for an authored public resource. |
| 50 | Held for privacy | Social correspondence has no public article basis. Keep the exchange private. |
| 51 | Held for privacy | Contact details and internal task metadata cannot support a profile. Require a public source. |
| 52 | Held for privacy | A role inferred from internal records remains unverified. Credit the project until independently documented. |
| 53 | Held for privacy | Private guidance should stay private. Reconsider if the subject publishes a relevant account. |
| 54 | Held for privacy | A personal meeting index is unsuitable for publication. Seek public event material. |
| 55 | [Organizing for CES](reviewed/projects/ces-2025.md) | Distinguish the planning group for CES 2026 from the misleading year in the legacy path. |
| 56 | [Software projects on GitHub](reviewed/projects/github-projects.md) | Use dated software examples. Avoid presenting an old repository count as current. |
| 57 | [Mira and Efficore](reviewed/projects/mira.md) | Trace the Mira name through the documented domain. Avoid unsupported dates. |
| 58 | [Annual Review 2024](reviewed/writings/annual-review-2024.md) | Keep the forty-question review format. Exclude the private answers and milestones. |
| 59 | Unfinished text | Only a title survives. Seek the original campus essay before writing a synopsis. |
| 60 | [Escapism and the design of a task](reviewed/writings/escapism-georgia-tech.md) | Develop the comparison of task design and escapism without personal disclosures. |
| 61 | Unfinished text | The title supplies no evidence for a psychological interpretation. Locate the full text. |
| 62 | Unfinished text | The catalog date and neighboring titles cannot establish the argument. Recover the essay. |
| 63 | Held for privacy | An unfinished personal journal entry needs a separate public version before consideration. |
| 64 | [MIT and Operation Frosh](reviewed/writings/mit-operation-frosh.md) | Preserve the Operation Frosh passage. Distinguish a visit from enrollment. |
| 65 | Unfinished text | A title alone cannot establish the author’s theory of motivation. Seek the draft. |
| 66 | [Nostalgia and the idea of a campus](reviewed/writings/nostalgia-burnout-georgia-tech.md) | Compare campus descriptions through the writing. Omit health references. |
| 67 | Unfinished text | The original discussion of trust is missing. Obtain the text before attributing a view. |
| 68 | Held for privacy | The single line identifies a private individual. Revisit only with a public work. |
| 69 | [Society, Status and Authenticity](reviewed/writings/society-status-authenticity.md) | Separate the catalog title from the argument in the published Credibility Debt essay. |
| 70 | [Reading Steins;Gate](reviewed/writings/steins-gate.md) | Distinguish a reader’s response from the encyclopedia entry about the story. |
| 71 | [A reflection after TreeHacks](reviewed/writings/treehacks-2025.md) | Separate the reflection’s catalog date from the actual hackathon weekend. |
| 72 | [Walk in the Park](reviewed/writings/walk-in-the-park.md) | Keep the author’s wording and distinguish the written piece from the framework article. |
| 73 | Unfinished text | Only the opening survives. Recover the rest of the year-end essay before summary. |

## Checks and handoff

1. Run `python3 preservation.py` in a full checkout to compare the original paths, excerpts and assets. Use `python3 preservation.py --queue` for the remaining work. Read the old source first. Start with the six missing texts in rows 59, 61, 62, 65, 67 and 73. Do not invent the author’s position from a title.
2. Run `python3 test_edition.py` and `JACKIPEDIA_OUT="$(mktemp -d)" python3 build.sh`. The six tests cover the source digests, noindex pages, publication boundaries, missing review files, image integrity, links, anchors, search, random selection and malformed content. A test replaces every one of the 73 old bodies with a marker and checks for leakage.
3. The editorial workspace compared all 144 original Markdown files in a history mirror, checked selected assets against their repository objects and tested a clean local build. Chromium checks covered widths of 320, 390, 768 and 1280 pixels, search, contents links and image enlargement. The standalone reader also passed offline search, gallery and backlink tests at 390 and 1280 pixels.
4. For every subsequent release use a fresh staging directory, check the host’s revision and storage, then verify the public search index, a restored URL, a held URL, image loading and a translated page. The old repository, caches and previous deployments can still expose material absent from this build. Keep private inputs out of this public repository.
