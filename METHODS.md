# Review method and limitations

[English overview](README.md) · [Обзор по-русски](README.ru.md)

## Reading the evidence

- [Evidence by source](evidence.csv) pairs each reported figure with its location, the check made and the limit of that check. The numbers match the [bibliography](sources.json). Where available, a digest identifies the exact PDF inspected locally. Empty digest fields indicate a different form of access.
- The [English](article-en.md) and [Russian](article-ru.md) articles are editable. Each PDF contains seven pages of text with two vector figures and one page of references. Keep the four SVG files next to the HTML and Markdown files. Page numbers in citations count from the first PDF sheet unless another numbering system is identified.
- For the reading site, serve the contents of this folder together at a single location. The static pages also work offline. The source links need internet access and some hosts may require sign-in.
- No third-party manuscripts, programs, notebooks, keys, wallets or trial logs are included.

## What was searched

Prior reviews were sought before extending the earlier two-case review. Searches included English and Russian web results, indexed Academia.edu text, DataCite metadata and Zenodo records. Terms included secp256k1, ECDLP, complete break, blind, recovery, benchmark and verification. We also looked for criticism by title and author. Sources [7–10] document earlier related work.

Example DataCite discovery queries on 16 December 2026 were

```text
titles.title:secp256k1
titles.title:ECDLP
descriptions.description:secp256k1 AND (titles.title:break OR titles.title:recovery OR titles.title:solving OR titles.title:broken OR titles.title:cracking OR titles.title:discrete OR titles.title:attack OR titles.title:Bitcoin)
```

Search totals overlap and include related versions. They do not measure unique studies screened. Inclusion required an explicit claim about secp256k1 and a public example, timing table or test that could be examined. Generic claims about a 256-bit curve without an identifiable connection to this curve were insufficient. The comparisons deliberately change the range [12] or group [13]. The selection is purposive and cannot estimate the prevalence of errors.

## Offline checks

From the repository root with Python 3.9 or later, run

```sh
python verify_review.py
```

This checks the dependencies in a graph transcribed from the accessible text of [2] § 6.2. An alternate graph checks that the traversal detects a path from the public input when one is present. The separate counting argument assumes a fixed output map from an index in 0 through 256. Its lower bound on misses applies to distinct targets only. The script also checks a unit conversion, an interval fraction, a simulation count, source identifiers and local links. No outside packages are used. The fourteenth reference covers how Bitcoin wallets use a pair of keys.

Verification of a transcription is limited by the transcription itself. The script cannot establish the authenticity of the papers, reproduce a hardware timing, confirm the absence of other logs or prove that the matched code is what was run. Source programs were never executed. The notebook check concerns only saved text and outputs.

## Attribution

The byline follows the editorial wording chosen for this publication. It does not certify the underlying AI model or its version.

## Independent checks still needed

1. Compare both [2] and [4] with the original typeset files, especially the per-trial inputs, the final assignment and the timer boundaries. The assessment used accessible text. Treat line numbers as approximate.
2. Check the version mismatch in [3] and whether other records for [5] or [6] supply a traceable full-curve trial. Names follow the PDFs where metadata varies.
3. For corrections, record the source version, stable link, page or section, and which concrete observation changes. Avoid sending any sensitive material. Revise both editions together and retain a version history.
