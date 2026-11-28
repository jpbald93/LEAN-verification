# Typeset audit — draft v0.3.1

**Result: completed; PDF builds, active references and numbering pass, and text/glyph checks pass.** The build has five underfull-box diagnostics and one persistent table-splitting diagnostic, detailed below. No blocking typeset defect was found.

Scope: typesetting, references, numbering, PDF extraction; no mathematical review. All source line numbers below refer to the supplied `PAPER.md`.

## Input and timing

- Audit started 2026-11-27 at approximately 15:41 UTC; this report was created before the first build, within the first minute. Completed approximately 15:47 UTC, within the 45-minute time-box.
- The local `PAPER.md` already identified itself as **Draft v0.3.1 — 2026-11-27** at lines 3–7 and contained the v0.3.1 revision entry at lines 594–603. No distinct replacement attachment/source was present; the supplied local v0.3.1 copy was used in place.
- Draft SHA-256 before and after: `992eb732389b7cd0659033ed97ac8227badb2cb38e115b974c37bf47d454f3ee`.
- Neither the draft nor any `.lean` file was modified.

## Build

The supplied paper does **not** itself record a Pandoc command. The command below is the one recorded in the job brief, with the required `geometry=margin=2.2cm` spelling:

```sh
pandoc PAPER.md -o v031.pdf --pdf-engine=xelatex -V geometry=margin=2.2cm -V fontsize=10pt -V mainfont="DejaVu Serif" -V monofont="DejaVu Sans Mono" -V colorlinks=true --toc
```

**Successful output:** `v031.pdf`, **13 pages**, 132,660 bytes, PDF 1.7, US Letter (612 × 792 pt). The command leaves paper size at its default; it does not request A4. PDF SHA-256: `278655e796108f167ac88c538712efe69b49127434b41ec2a86717edbab4db4a`.

### Toolchain and setup diagnostics

Initially `pandoc`, `xelatex`, `pdftotext`, and `pdfinfo` were unavailable. `sudo -n true` returned `sudo: interactive authentication is required`. Ubuntu packages were therefore downloaded and extracted into `/tmp/opencode/typeset-v031/root`, with no system installation. The build environment is recorded in `/tmp/opencode/typeset-v031/env.sh`; reproduce in this session with `source /tmp/opencode/typeset-v031/env.sh` before the command above.

Versions: Pandoc **3.7.0.2**, XeTeX **3.141592653-2.6-0.999997 (TeX Live 2025/Debian)**, LaTeX2e **2025-11-01**, Poppler **26.01.0**, DejaVu fonts **2.37**. `pdffonts` confirms six embedded DejaVu font subsets with Unicode mappings.

The following setup failures occurred and were resolved before the successful build:

1. `Could not find data file /usr/share/pandoc/data/templates/default.latex` — set `pandoc_datadir` to the extracted package data.
2. `! LaTeX Error: File 'lmodern.sty' not found.`, followed by `! Emergency stop.` — extracted the `lmodern` package.
3. `xdvipdfmx:fatal: Unrecognized paper format: a4` (four occurrences in that failed attempt) — pointed `XDG_CONFIG_HOME` at the extracted `paperspecs` configuration. No paper-size flag was added to the requested command.
4. During creation of the local XeLaTeX format: `No file TS1lmr.fd.` and `I couldn't find the file language.dat, I will try the file hyphen.tex`. The format completed successfully with the distributed English hyphenation fallback. These are setup messages, not missing glyphs in the paper; no language option is requested by the build command.

The final exact-command stdout and stderr captures, `v031.build.stdout.log` and `v031.build.stderr.log`, are empty. Pandoc's quiet output does **not** expose all XeLaTeX diagnostics. A second, equivalent build with `--verbose` retained every engine pass in `v031.verbose.stderr.log`. Its extracted text is byte-identical to `v031.txt`. Separately generated `v031.tex` was compiled three times with logs retained; its final extracted text is also byte-identical. The diagnostic PDFs are in `v031_diagnostics/`; they do not replace the exact-command PDF.

## Every build warning and box diagnostic

The verbose Pandoc build ran XeLaTeX four times. Counts below distinguish actual engine messages from Pandoc's additional warning summaries.

| Diagnostic | Occurrences / resolution | Location and effect |
|---|---|---|
| `Package hyperref Warning: Rerun to get /PageLabels entry.` | Engine pass 1 only; also repeated in Pandoc's warning summary | Cleared on later passes. |
| `LaTeX Warning: Label(s) may have changed. Rerun to get cross-references right.` | Engine passes 1 and 2; each also repeated in a Pandoc summary | Cleared on passes 3 and 4. No final undefined-reference or undefined-citation warning. |
| `Underfull \hbox (badness 1005) in paragraph at lines 80--80` | Once per engine pass | Page 1 title: “Max Noether’s AF+BG theorem and the general Cayley–”. Source line 1. No formula or table. |
| `Underfull \hbox (badness 1348) in paragraph at lines 830--858` | Once per engine pass | Page 10, pinned-tree paragraph, source lines 441–456: line containing `standard axioms only)`, tamper-suite `PASS`, and start of `checks/…`. No formula or table. |
| `Underfull \hbox (badness 1107) in paragraph at lines 830--858` | Once per engine pass | Page 10, same paragraph: `checks/AxiomsAll.lean`, `cayleyBacharach_cubic_full`, and axiom names. No formula or table. |
| `Underfull \hbox (badness 1205) in paragraph at lines 885--902` | Once per engine pass | Page 11, prior-art paragraph, source lines 476–486: `CayleyBacharach/L15Classical.lean : Classical.l15_cb`, followed by “together with the scalar-span”. Paragraph includes the inline formula `F = a F₁ + b F₂`; the diagnosed line is its preceding declaration citation. No displayed formula/table; formula survives extraction. |
| `Underfull \hbox (badness 4279) in paragraph at lines 1027--1031` | Once per engine pass | Page 12, bibliography item 7, source line 563: `lean-eval`, `bezout_projective_multiplicity`. No formula or table. |
| `ignored error: Infinite glue shrinkage found in box being split` | Once per engine pass, persistent through final pass | **Verification longtable, pages 8–9**, source lines 393–402; emitted immediately before page 8 is shipped. See inspection below. |

The final pass therefore has **five underfull hboxes, zero overfull hboxes, zero overfull/underfull vboxes, zero missing-character messages, and the one table-splitting diagnostic**. There are no other warning/error diagnostics in the final engine output. The earlier underfull boxes repeat unchanged across passes; they are not twenty distinct layout locations.

Evidence: final verbose pass diagnostics at `v031.verbose.stderr.log:1884–1911`; complete final standalone log at `v031_diagnostics/v031.log`. The standalone generated `.tex` uses lines 832–860, 887–904, and 1030–1034 for the corresponding paragraphs because its wrapping differs slightly from Pandoc's internal `.tex`.

### Formula/table-specific inspection

- Pandoc's AST contains **zero Math nodes and zero displayed formulas**. Formula-like material in this Markdown is backtick-delimited inline code, rendered in DejaVu Sans Mono. Thus there is no displayed-formula overfull/underfull box to report. Literal underscores, braces and carets are retained as supplied, rather than interpreted as mathematical subscripts/superscripts. This is a presentation characteristic of the source, not glyph loss introduced by this build.
- There is **one table**, the §7 verification table. None of the five underfull-box diagnostics falls within it. The separate infinite-glue-shrinkage message does.
- Inspected rasterized PDF pages 8 and 9 (`v031_diagnostics/page8.png`, `page9.png`). The header repeats correctly on page 9. All eight rows are visible: gate, kernel replay, tamper, conclusion mutations, contradiction probe, hypothesis ablation, linter, definition inventory. The page break is between the tamper and conclusion-mutations rows. No row is clipped, overprinted or lost; the closing rule and following prose are visible. The persistent diagnostic is retained as a **nonblocking layout warning**, not silently treated as a clean log.
- Page 5 (`page5.png`) was also inspected for the long exact-sequence expression, sum signs, membership signs, subscripts and the AF+BG statement. These render legibly as the source's inline notation.

## Reference audit

Method: extract references across line breaks, including plurals, lists, ranges, subparts and the revision log; distinguish declarations from citations; resolve against actual bold statement labels, section headings and list items. `typeset_checks.py` and `v031.checks.json` retain every extracted occurrence and its line number.

**75 active internal reference expressions, expanding to 81 individual targets; all resolve with the correct kind.** There are **29 forward target occurrences**, all to existing objects. Eight external Fulton expressions and two quoted obsolete spellings are listed separately below. No active internal reference points to a missing section or to the wrong statement kind.

The following table groups identical references while retaining **every occurrence line**. Ranges/lists in the revision log are shown explicitly, with each constituent checked.

| reference | target exists | kind correct | note |
|---|---|---|---|
| §2 | Yes | Yes: section | Uses 96, 285, 533, 602; heading 87. The counterexample is at 122–126. |
| §3 | Yes | Yes: section | Use 472; heading 151. |
| §5 | Yes | Yes: section | Uses 286, 472; heading 246. Steps A/B exist at 256/264. |
| §7 | Yes | Yes: section | Uses 7, 511, 591, 595; heading 382. |
| Section 7 | Yes | Yes: section | Use 84; heading 382. |
| §8 | Yes | Yes: section | Uses 26, 27, 73, 74, 75, 503, 590, 598; heading 458. |
| §9 | Yes | Yes: section | Uses 52, 113, 126, 181, 195, 601; heading 509. |
| item 5 | Yes | Yes: list item | Use 181; explicitly scoped to §9, item begins 530 (“Not covered”). |
| item 6 | Yes | Yes: list item | Uses 52, 113, 195; explicitly scoped to §9, item begins 537 (“Common components”). |
| Definition 2.4 | Yes | Yes: definition | Uses 326, 331; declaration 132. |
| Definitions 2.1, 2.2, 2.4, 2.5 | Yes, all four | Yes: definitions | Use 579–580; declarations 99, 109, 132, 139. |
| Theorem 3.1 | Yes | Yes: theorem | Use 49; declaration 157. |
| Theorem 3.3 | Yes | Yes: theorem | Uses 50, 162, 237, 506, 594, 599; declaration 188. |
| Lemma 3.2 | Yes | Yes: lemma | Use 580; declaration 165. |
| Lemma 3.2(b) | Yes | Yes: lemma subpart | Use 533; subpart begins 176. |
| Lemma 3.2(c) | Yes | Yes: lemma subpart | Uses 506, 600; subpart begins 183. |
| Theorem 4.1 | Yes | Yes: theorem | Uses 55, 315, 343; declaration 204. |
| Theorem 4.2 | Yes | Yes: theorem | Use 56; declaration 218. |
| Theorem 4.3 | Yes | Yes: theorem | Uses 54, 463; declaration 229. |
| Theorems 4.1–4.3 | Yes, all three | Yes: theorems | Use 581; declarations 204, 218, 229. |
| Theorem 5.1 | Yes | Yes: theorem | Use 60; declaration 248. |
| Theorem 5.2 | Yes | Yes: theorem | Uses 61, 301, 338, 370; declaration 279. “A corollary” at 61 describes its role, while its formal label is correctly cited as Theorem 5.2. |
| Theorem 5.5 | Yes | Yes: theorem | Use 581; declaration 295. |
| Theorem 6.1 | Yes | Yes: theorem | Uses 66, 143; declaration 307. |
| Corollary 6.2 | Yes | Yes: corollary | Use 327; declaration 320. |
| Corollary 6.2b | Yes | Yes: corollary | Use 377; declaration 325. |
| Theorem 6.3 | Yes | Yes: theorem | Uses 63–64, 347, 434, 498, 588; declaration 329. In particular, this is not a lemma. |
| Theorem 6.4 | Yes | Yes: theorem | Use 376; declaration 347. |
| Theorems 6.3 and 6.4 | Yes, both | Yes: theorems | Use 582; declarations 329, 347. |
| Lemma 6.4.1 | Yes | Yes: lemma | Uses 339, 499, 582, 590; declaration 354. The forward use at 339 is valid. |
| Theorem 6.5 | Yes | Yes: theorem | Uses 68, 379, 589; declaration 374. |
| “Two remarks about this definition” | Yes: following prose | Yes: unnumbered remarks | Line 119 refers to “First” at 122 and “Second” at 128, following Definition 2.3. No numbered Remark is claimed. |
| “consequences or remarks” | Not a numbered reference | N/A | Line 541 is generic prose. No `Remark N` declarations or references occur. |

Additional local pointers checked: “the next corollary” at 323 points to Corollary 6.2b; “(a) and (b)” at 185 point to Lemma 3.2's existing subparts. The word “items” at 424 is a count of the external blind-audit inventory, not an internal `item N` citation.

### Apparent missing/wrong-kind references: complete disposition

| reference | target exists | kind correct | note |
|---|---|---|---|
| Fulton §5.3 and §5.5–5.6, line 35 | Not internal targets | N/A | Explicitly scoped to Fulton's *Algebraic Curves*. Range includes §5.5 and §5.6. Not defective references to this paper. |
| Fulton §5.3, line 239 | Not an internal target | N/A | Explicitly attributed to Fulton. |
| Fulton §3.3, §5.1, §5.3, §5.5, §5.6, lines 553–555 | Not internal targets | N/A | Bibliography item 1; external section existence is outside this internal-reference audit. |
| Quoted `§3.3`, line 599 | **No subsection 3.3** | **No, if used as a current section reference** | Revision log explicitly says this obsolete spelling was replaced by Theorem 3.3. Intentional historical quotation, not an active broken reference. |
| Quoted `§3.2(c)`, line 599 | **No subsection 3.2(c)** | **No, if used as a current section reference** | Same revision-log sentence explicitly replaces it with Lemma 3.2(c). Intentional historical quotation. |
| “Theorem 3.2” implied by the job's range 3.1–3.3 | **No theorem with this label** | **No: 3.2 is a lemma** | Brief inventory inconsistency; not a reference appearing in the draft. Lemma 3.2 is present once. |
| “Theorem 6.2” implied by the job's range 6.1–6.5 | **No theorem with this label** | **No: 6.2 is a corollary** | Brief inventory inconsistency; not a reference appearing in the draft. Corollary 6.2 and Corollary 6.2b are present once each. |

## Numbering audit

The draft uses a **shared sequence across statement kinds**, with inserted suffix `6.2b` and nested `6.4.1`. Counts: **6 definitions, 14 theorems, 2 lemmas, 2 corollaries = 24 numbered objects**. Each declaration occurs exactly once, in the following order. Repeated citations in prose/revision history are not duplicate declarations.

| reference | target exists | kind correct | note |
|---|---|---|---|
| Definition 2.1 | Yes, once | Yes | Source 99; PDF p. 3. |
| Definition 2.2 | Yes, once | Yes | Source 109; PDF p. 3. |
| Definition 2.3 | Yes, once | Yes | Source 115; PDF p. 3. |
| Definition 2.4 | Yes, once | Yes | Source 132; PDF p. 3. |
| Definition 2.5 | Yes, once | Yes | Source 139; PDF p. 3. |
| Definition 2.6 | Yes, once | Yes | Source 146; PDF p. 3; statement continues on p. 4. |
| Theorem 3.1 | Yes, once | Yes | Source 157; PDF p. 4. |
| Lemma 3.2 | Yes, once | Yes | Source 165; PDF p. 4; subparts (a), (b), (c) once each, in order. |
| Theorem 3.3 | Yes, once | Yes | Source 188; PDF p. 4. |
| Theorem 4.1 | Yes, once | Yes | Source 204; PDF p. 4; statement continues on p. 5. |
| Theorem 4.2 | Yes, once | Yes | Source 218; PDF p. 5. |
| Theorem 4.3 | Yes, once | Yes | Source 229; PDF p. 5. |
| Theorem 5.1 | Yes, once | Yes | Source 248; PDF p. 5. |
| Theorem 5.2 | Yes, once | Yes | Source 279; PDF p. 6. |
| Theorem 5.3 | Yes, once | Yes | Source 283; PDF p. 6. |
| Theorem 5.4 | Yes, once | Yes | Source 290; PDF p. 6. |
| Theorem 5.5 | Yes, once | Yes | Source 295; PDF p. 6. |
| Theorem 6.1 | Yes, once | Yes | Source 307; PDF p. 6. |
| Corollary 6.2 | Yes, once | Yes | Source 320; PDF p. 6. |
| Corollary 6.2b | Yes, once | Yes | Source 325; PDF p. 7; intentional insertion after 6.2. |
| Theorem 6.3 | Yes, once | Yes | Source 329; PDF p. 7. |
| Theorem 6.4 | Yes, once | Yes | Source 347; PDF p. 7. |
| Lemma 6.4.1 | Yes, once | Yes | Source 354; PDF p. 7; nested after 6.4, before 6.5. |
| Theorem 6.5 | Yes, once | Yes | Source 374; PDF p. 7. |

**Duplicates:** none. **Gaps in the draft's shared sequence:** none; `6.2b` is an explicit insertion, not evidence of a missing numbered object `6.2a`. **Forward references to nonexistent numbers:** none. The literal theorem-only ranges in the brief have the two kind mismatches listed above; creating extra Theorems 3.2 and 6.2 would duplicate numbers rather than repair the draft.

Sections 1–9 occur once as body headings and once as TOC entries, in order. Their source lines / body pages are: 1: 30 / 2; 2: 87 / 3; 3: 151 / 4; 4: 202 / 4; 5: 246 / 5; 6: 303 / 6; 7: 382 / 8; 8: 458 / 10; 9: 509 / 11. All TOC page numbers match. The four numbered “What is proved” items, two numbered proof steps, six limitations, and ten bibliography entries are consecutive within their respective lists.

## PDF text extraction and glyph check

Commands run on the **exact-command** PDF:

```sh
pdftotext -layout v031.pdf v031.txt
pdftotext -bbox-layout v031.pdf v031.bbox.html
pdfinfo v031.pdf
pdffonts v031.pdf
python3 typeset_checks.py
```

- `pdfinfo`: **13 pages**. The text extraction independently has 13 page segments.
- **All 9 numbered section headings and all 24 numbered statement headings are present** as body headings, on the pages recorded above. Section headings' TOC repetitions are accounted for separately.
- All **627 inline-code occurrences (298 distinct strings)** have their string represented in the PDF extraction after whitespace normalization and allowance for line-end hyphenation. This includes the formula strings, code identifiers, Unicode subscripts and special symbols; **zero distinct strings are missing**. This is a string-presence check, not a claim that repeated short strings establish occurrence-by-occurrence layout identity.
- `??`: **0**. Unicode replacement character U+FFFD: **0**. Empty/filled square placeholders U+25A1/U+25A0: **0**. NUL: **0**. XeLaTeX `Missing character` diagnostics: **0**.
- `pdffonts` reports DejaVu Serif regular/bold/italic and DejaVu Sans Mono regular/bold/oblique; all six are embedded and have Unicode mappings. No fallback/substitution warning appears in the successful document build.
- Visual spot checks of p. 5 formulas and pp. 8–9 table corroborate extraction. The bbox diagnostic lists ordinary right-margin punctuation/hyphen protrusion from microtype; these are not overfull TeX boxes or off-page text. No word extends beyond the physical page.
- The revision log marked “not for publication” is included on p. 13 by the exact command. This is expected for the requested full-draft audit; publication filtering is not part of this build.

## Evidence files

- `v031.pdf`, `v031.txt`, `v031.pdfinfo.txt`, `v031.pdffonts.txt`.
- `v031.build.stdout.log`, `v031.build.stderr.log`: successful exact-command captures.
- `v031.verbose.stdout.log`, `v031.verbose.stderr.log`: equivalent verbose build, including transient and final diagnostics.
- `v031.tex`, `v031.ast.json`; `v031.xelatex.pass1.log`, `pass2.log`, `pass3.log` (each prefixed `v031.xelatex.`).
- `v031_diagnostics/v031.log`, diagnostic PDFs and matching text extractions, plus page 5/8/9 images.
- `typeset_checks.py`, `v031.checks.json`: occurrence inventory, target resolution, heading-page checks, formula/code text checks and bbox evidence.

## BLOCKING

**None for this draft's requested build, active internal references, shared numbering, or PDF text/glyph integrity.**

Nonblocking follow-ups: the persistent longtable glue-shrinkage diagnostic; the five loose-line diagnostics; and the brief's two theorem/lemma/corollary inventory mismatches. The two nonexistent subsection spellings occur only as explicitly obsolete examples in revision history. These have all been reported rather than edited in the read-only draft.

DONE
