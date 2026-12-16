# Reviewing five claims about breaking secp256k1

[Read the article](https://truegeologist.github.io/secp256k1-claims-review/) · [Читать по-русски](https://truegeologist.github.io/secp256k1-claims-review/ru.html) · [English PDF](secp256k1-audit-en.pdf) · [PDF на русском](secp256k1-audit-ru.pdf)

[Русское описание проекта](README.ru.md) · [Full text on GitHub](article-en.md)

Can a program recover a randomly chosen Bitcoin private key if the tester supplies only its public key? We examined five publications, with two more studies for comparison. **None of the five demonstrated fast recovery under those conditions.** This is a review of the available evidence. The authors’ programs were not run.

## What the evidence shows

| Reports | What we found | Read the analysis |
| --- | --- | --- |
| Oruç, 2 July 2026 | The published test uses the reference answer in its own calculation. | [The 1,000 trials](article-en.md#how-a-program-got-a-thousand-answers-right) |
| Werner, 19 January 2026, and Oruç, 23 October 2026 | A worked example uses the unknown number. A separate timed test receives additional inputs prepared with it. | [What was known in advance](article-en.md#what-was-known-before-the-calculation-began) |
| Usman, 6 June 2026, and Aguilera Katayama, 17 August 2026 | The quoted times of 8.4 and 5 milliseconds could not be tied to a verifiable full-size trial. | [The timing claims](article-en.md#where-the-millisecond-figures-came-from) |

The [evidence table](evidence.csv) pairs each claim with a source location and the limits of our check. The [bibliography](sources.json) lists 14 sources. See [the review method](METHODS.md) for the selection criteria and open questions.

## Run the checks

Download or clone this repository. From its root, run the following command using Python 3.9 or later.

```sh
python verify_review.py
```

[The script](verify_review.py) uses the Python standard library and runs offline. It checks a manually transcribed graph of which inputs affect the reported score, arithmetic bounds, source identifiers and local links. A successful run exits with status 0. No wallet, private key or network access is needed.

For example, one procedure in the paper dated 2 July has at most 257 distinct outputs **if the stopping step alone determines the answer**. On 1,000 distinct targets that means at least 743 errors or omissions. This bound applies to the separate procedure, not to the test that reads the reference answer.

[Read the conclusion](article-en.md#conclusion) · [See the two comparison studies](article-en.md#what-changes-when-the-search-is-narrowed)

## Corrections

Please use Issues to point to a public source, its version, the relevant page or section and the finding that would change. Do not include private keys, wallet data or other secrets.

The review covers material available through 16 December 2026. Artificial intelligence was used for the literature search, analysis, checking code, writing and translation.
