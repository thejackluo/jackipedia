# Editing Jackipedia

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
