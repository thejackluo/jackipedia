# Editing Jackipedia

## Production handoff · 2026-12-27

The [restored edition](RESTORATION.md) was verified on the public domain. For a new release check the current host configuration before acting. As of this release the production resource uses a standalone Dockerfile in Coolify that clones this repository during image creation. A merge alone is insufficient. With deployment authorized, use **Deploy (without cache)** for the existing Jackipedia resource so a cached clone cannot serve an earlier edition. Watch for a completed rolling update. Check the real HTTPS domain, expected count, search, a restored article, backlinks, translation, images and a held route. Record the revision and checks here. Routine content releases do not require DNS edits. Keep operational identifiers and account details out of this public repository.

## 2026-12-27 | Restored edition

Start with [the complete review](RESTORATION.md). The following instructions supersede earlier counts, redirects and path conventions. Leave the older sections as revision history.

- For the 73 archived English paths, use `reviewed/section/slug.md` for public text. The original `wiki/` files remain intact, including their tables and photo references. The other 77 active pages still use `wiki/`. Search, contextual backlinks and random selection all come from index.md. Retired routes are a historical inventory, so a restored URL stays in retired.txt.
- To promote one of the six unfinished entries, obtain the missing public text, verify the evidence and write a separate reviewed file. Update the decision and rationale in review-73.json, keep its original digest, add the exact title to index.md and create a relevant incoming link. Check the prior wording and pictures. A privacy hold requires an independently public basis and a new privacy review. Do not add personal names or excerpts to the public log.
- Cite each point. Keep a complete thought together when a short follow-up depends on the first sentence. A line beginning with `> ` may preserve a fragment exactly, even where the notebook supplied no final punctuation. Verify it against the source and credit it accurately. A previous editor’s words are not automatically Jack’s words. Use descriptive alt text for every reviewed image.
- Build only to a clean directory. Run the tests and checks in RESTORATION.md. Record new totals and the source revision separately from deployment status.

## 2026-12-27 | Illustrated edition and preservation

The source before this pass is `420d395bf5d6554f367d5fcdc63e71e7c2dd23f7`. The intact pre-rewrite edition is pinned in preservation.py at `fa98f84c43f6a3a3fbab5e928d409234453bb7da`. It contains 144 article files, with 131 image references to 111 distinct paths. Some image paths were already broken. Do not infer the number of valid photographs from the path count.

### Where a new editor should begin

1. Run `python3 preservation.py --queue` locally. It lists omitted articles, translations and redirects, then short articles worth developing. Leave this list out of the website. The 83 files outside the English catalog include many things besides stubs.
2. Read the file and compare it with `python3 preservation.py --original writings/vivarium`, substituting the actual slug. In a full clone this recovers the whole article, including its original wording, tables and photo placements. Redirects and old translations may have source text worth keeping. Never reset the working tree to recover an article.
3. For an unfinished public subject, verify an original source, explain a concrete detail in context, and add a sentence from a related article that makes sense on its own. Preserve the title history, voice, precise examples and existing point IDs. Avoid attributing a previous editor’s opinion to Jack. Use a line beginning with `> ` for an exact passage from the earlier entry, followed by a source and point ID. Keep biographical claims out of interpretation. Retain drafts in place even when they cannot be published.
4. Review privacy before changing the catalog, including translations and image metadata. A source file in this repository is publicly accessible even if omitted from the website. Do not put private material into a new draft. Keep unpublished pages out of index.md, search, random, links, photographs and the navigation. For a previously served URL, keep its route in retired.txt. Placeholder pages carry no draft content. Check the redirect map before promoting an old slug.
5. Keep images at their original paths. Run `python3 preservation.py --photos` to inspect placements locally. Review the actual pixels, source, licensing, alt text, metadata and surroundings before adding a record to illustrations.json. Preserve the original when a file is invalid. The old roof.jpg contains HTML. Do not copy whole folders, show private screenshots or change an existing photo to satisfy a hash. The first image is the thumbnail and subsequent images form a gallery. An image can appear on several pages.
6. In a full checkout run `python3 preservation.py`, `python3 test_edition.py` and a clean build into a fresh output directory. Compare old and new Git paths and review the rendered page. Check both themes, narrow screens, keyboard navigation, enlarge and close, section jumps and source links. Use a new staging directory because an old web root can contain files outside the current catalog. Keep prior data backed up separately.
7. End each pass with a dated log entry and handoff. Record the source revision, material restored or held back, checks, unresolved evidence and deployment status. Repository history is separate from a host deployment.

### This pass

The illustrated edition has 77 English articles, seven translated summaries, 476 cited passages and 286 contextual links. A passage can contain multiple sentences in an original quotation. Thirteen distinct reviewed files supply 17 image placements including the homepage. Twelve articles gained text and nine passages were preserved verbatim. Additional presentations include five infoboxes, a photograph gallery, tables of contents and a featured article on the main page. Existing paths, archived versions, photos and drafts remain intact.

The next pass should check the original primary text for the shorter book and essay entries, compare older translations with the reviewed summaries and evaluate more non-sensitive photos. Check historical references for stale filenames and HTML masquerading as an image. The new editorial tools do not publish the recovery list or expose the old revisions on the site. Live host deployment remains unverified.

## 2026-12-27 | First sentence-linked edition

This edition starts from fa98f84c43f6a3a3fbab5e928d409234453bb7da. The revision in Git and the version served by a web server must be checked separately. See log.md for reader-facing changes.

### Coverage and evidence

- The earlier revision's history listed 144 wiki Markdown paths including translations. The catalog now has 77 English articles, including 16 new paths. Seven Chinese or Japanese summaries accompany selected articles. The build creates 15 redirects and 64 noindex notices for excluded or historical URLs, including three known older routes outside that inventory. Existing off-catalog Markdown remains in Git. Removing a page from a build cannot remove copies in Git history, archives, old deployment folders or search caches.
- The public article set includes 418 sentences with source keys and 281 contextual links back to the original passage. Every article has at least one incoming link. Mentions are selected by the writer. Spelling matches alone never create a public assertion.
- First-person histories establish what the author reports. Separate outcomes from plans, ideas from releases and test results from production. In particular, the Rolo concept and team development dates refer to different milestones. The account of Juno describes controlled tests. The private collection is discussed only at the architectural level described in public writing.
- Some references point to the earlier public edition. These preserve provenance for reading notes and works whose full text could not be verified independently. A named archival reference without a URL avoids directing readers to unrelated details. Check the original work before promoting a secondary inference to fact.
- Do not put private notes, addresses, contact histories, personal records, credentials, server details, internal conversations or unreleased plans into this repository. An unlisted file is still visible on GitHub. Never mirror a private vault into this checkout.

### Editing an article

Add its path and exact title to index.md. In wiki/section/slug.md use a single H1, optional H2 headings and one complete sentence per line. Blank lines separate paragraphs. Use the following pattern.

    [[projects/juno|Juno]] examines how a browser agent can reuse a website operation. [^remember] <!-- operation -->

The target becomes a topic. The same sentence appears under “In other articles” on the target page. Its source link ends in #p-operation. Keep the point name stable when rephrasing. Write a bullet that makes sense away from its original paragraph, name the subject, and include important qualifications in that sentence. For several sources, join their keys without spaces. Define each key in sources.json with a display label and a public HTTPS URL, or a named archival reference. Review translations.json if the subject changes. Use retired.txt to cover removed routes left by earlier builds.

### Verification and handoff

Run from the repository root with Python 3.10 or newer, Git and Pandoc installed.

    python3 test_edition.py
    JACKIPEDIA_OUT="$(mktemp -d)" python3 build.sh

Use a fresh directory for the release. The tests exercise every internal route, fragment and reverse sentence, as well as unlisted files, duplicate anchors and invalid citations. Review rendered source labels manually. The default output is the legacy web root /var/www/jackipedia. The build performs no Git writes. History shows revision dates and short hashes without projecting arbitrary commit messages.

Before deployment verify the host's checkout, storage and document root. The old build log includes a disk space error. Preserve any later server edits. Build in a fresh staging directory, verify it, and switch the document root as a unit through the hosting system. An in-place build cannot protect against unknown old files or assets. Confirm the live article count and test /wiki/concepts/agent-memory.html, a source jump, a translation, a retired route and the search index before recording deployment.

For the next pass, record the date, revision, new evidence, unresolved conflicts, coverage, tests and host status. Priorities are original publications for archival references, additional safe articles from the older collection and versioned translations. Never infer a biographical detail from a fictional narrator.

## 2026-12-27 | Article and reader follow-up

After the restored edition, the guide pass updated five entries. The next pass revisited twelve others. The edition now has 132 English entries, 951 cited passages, 464 reverse links, 37 verbatim excerpts and 50 picture placements using 41 paths. The earlier review still describes its own release.

The seven gallery additions are unchanged JPEGs from the author’s public portfolio at revision `51e0386bf2a7cb69fb223a315ada60039e0580d0` in thejackluo/jack. Each file maps from `website/public/gallery/bNN.jpg` to `assets/photos/gallery-bNN.jpg`. Use the gallery catalog for captions. The New York, Vivarium, recording, China and city photography pages share these images. Preserve the sources and distinguish the photograph from the scene it suggested.

The link preview is optional. It reads previews.json, generated only from the published article catalog. It must never fetch Markdown, draft titles or unpublished pictures. Check pointer hover, keyboard focus, Escape, direct touch navigation and both themes. On the New York page open the bridge photograph and check the five-picture sequence, wraparound, caption changes, keyboard arrows and close. Test at phone and desktop sizes. Running the public build and six edition tests also checks that every preview matches a public article and each preview image belongs to that article.

## 2026-12-27 | Books and short entries

The source before this pass is df7c38ab0c498f6c5b6e031ca4aa73e4d552f165. This revision expands 19 short entries plus Goodreads and Liminal. It keeps the 73 archived originals and their decisions intact. Use the shelf image as evidence for what Goodreads displayed. The separate notes sometimes record impressions at partial completion. Avoid converting differences into a story about a change of opinion.

The catalog still has 132 English entries and seven translated summaries. Sourced passages rose from 951 to 1,012 and contextual reverse links from 464 to 479. The edition uses 54 placements of 41 reviewed image files and 12 infoboxes. All six edition tests passed. Browser checks rendered all 21 edited entries at widths of 320, 390, 768 and 1280 pixels. No horizontal overflow was observed. The six held drafts still need original text. Check the merged revision against the live HTTPS domain after deployment.
