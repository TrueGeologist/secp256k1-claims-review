"""Offline checks for the review of five claims about breaking secp256k1. Python 3.9+.

No network, keys, third-party code or additional packages are needed.
The graph is a transcription, not a parser. Confirm its edges against [2] § 6.2.
Reported trial counts are input data, not independently observed successes.
"""
import csv
import json
import re
from decimal import Decimal
from html.parser import HTMLParser
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent


def check(ok, where):
    if not ok:
        raise ValueError(where)


def leaves(edges, x):
    if x not in edges:
        return {x}
    return set().union(*(leaves(edges, k) for k in edges[x]))


def score():
    # One prepared item. Fields remain separate. Assume normal completion.
    # This is the data path for the match counter only, excluding the clock.
    edges = {
        "point_work": ("public_point", "constants"),
        "intermediate": ("reference", "constants"),
        "candidate": ("intermediate", "constants"),
        "match": ("candidate", "reference")
    }
    for node in ("candidate", "match"):
        check(leaves(edges, node) == {"reference", "constants"}, node)
    # Sensitivity control. Add a path from the point. The check must find it.
    alt = dict(edges, candidate=("point_work",))
    check("public_point" in leaves(alt, "match"), "positive control")
    check("reference" not in leaves(alt, "candidate"), "negative control")
    check("reference" in leaves(alt, "match"), "scoring control")
    print("[2] Transcribed graph: the batch score uses the reference and constants.")


def arithmetic():
    # Separate procedure in [2]. The final output is a fixed function of
    # a single index. A repeated target need not count as another output.
    capacity = len(range(0, 256 + 1))
    misses = 1000 - capacity
    check((capacity, misses) == (257, 743), "conditional counting bound")
    print("[2] At most 257 outputs. At least 743 misses on 1,000 distinct targets.")
    check(Decimal("0.005") * 1000 == 5, "unit conversion")
    print("[6] 0.005 s = 5 ms. A unit conversion, not a measured runtime.")
    # Standard group order from [1], SEC 2 v2.0 § 2.4.1.
    n = int("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFE"
            "BAAEDCE6AF48A03BBFD25E8CD0364141", 16)
    check((2**88) * 10**50 < n - 1, "interval fraction")
    print("[12] Largest stated interval / nonzero range =", format(Decimal(2**88)/(n-1), ".5E"))
    counts = {7: 200, 31: 200, 79: 200}
    check(sum(counts.values()) == 600 and n not in counts, "simulation total")
    print("[13] 600 reported simulations, all three orders small.")


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.hrefs = []
        self.images = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            self.ids.append(values["id"])
        if tag == "a":
            self.hrefs.append(values["href"])
        if tag == "img":
            check(bool(values.get("alt")), "Missing image alternative text")
            self.images.append(values["src"])


def check_editions():
    refs = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))
    byid = {r["id"]: r for r in refs}
    check(set(byid) == set(range(1, 15)) and len(refs) == 14, "source ids")
    with (ROOT / "evidence.csv").open(newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))
    check(Counter(x["role"] for x in rows) == {"claim":5, "comparison":2, "prior work":1}, "roles")
    check({int(r["source_id"]) for r in rows} == {2,3,4,5,6,7,12,13}, "ids")
    for row in rows:
        source = byid[int(row["source_id"])]
        check(row["source_url"] == source["url"] and row["source_locator"] == source["locator"]
              and row["author"] == source["author"], "source details")
        digest = row["sha256_of_source_pdf_if_read_locally"]
        check(not digest or re.fullmatch("[0-9a-f]{64}", digest), "digest format")
    for lang, name in (("ru", "ru.html"), ("en", "index.html")):
        md = (ROOT / f"article-{lang}.md").read_text(encoding="utf-8")
        body = md.rsplit("\n---\n", 1)[0]
        check({int(k) for k in re.findall(r"\[(\d+)\]", body)} == set(byid), lang + " citations")
        check(all(ref["url"] in md for ref in refs), lang + " bibliography")
        parser = Links()
        parser.feed((ROOT / name).read_text(encoding="utf-8"))
        parser.close()
        figures = {f"answers-{lang}.svg", f"midpoint-{lang}.svg"}
        check(set(parser.images) == figures, name + " figures")
        check(all((ROOT / f).is_file() and f in body for f in figures), name + " figure files")
        check(len(parser.ids) == len(set(parser.ids)), name + " duplicate anchors")
        repository = "https://github.com/TrueGeologist/secp256k1-claims-review"
        check({link for link in parser.hrefs if link.startswith("https:")} ==
              {r["url"] for r in refs} | {repository}, name + " bibliography and repository")
        for link in parser.hrefs:
            if link.startswith("#"):
                check(link[1:] in parser.ids, link)
            elif not link.startswith("https:"):
                check((ROOT / link).is_file(), link)
    print("Both editions refer to 14 sources. CSV, figures and local links passed.")


if __name__ == "__main__":
    score()
    arithmetic()
    check_editions()
    print("No authors' experiments were run. These checks do not authenticate the reports.")
