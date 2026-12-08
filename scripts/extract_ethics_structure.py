#!/usr/bin/env python3
"""
Rebuild and audit the Ethics part of scripts/corpus_index.json (stdlib only).

For every proposition of the Ethics, record what follows its demonstration, in order:
c = corollary, s = scholium (e.g. E4p45 -> "sccs"). Two independent public-domain sources:

  * Latin text, The Latin Library: https://www.thelatinlibrary.com/spinoza.ethica1.html ... ethica5.html
  * R. H. M. Elwes's English translation, Project Gutenberg #3800:
    https://www.gutenberg.org/cache/epub/3800/pg3800.txt

Usage:
  python3 scripts/extract_ethics_structure.py --download SRC_DIR   # fetch the 6 source files once
  python3 scripts/extract_ethics_structure.py SRC_DIR               # compare sources with the index
  python3 scripts/extract_ethics_structure.py SRC_DIR --json        # print the Latin-derived structure

The comparison is strict and order-sensitive. Where both sources agree, the index must hold
exactly that sequence. Where they disagree, a human ruling must be recorded under
provenance.adjudications as {"ruling": "<sequence>", "note": "..."} and the index must match
the ruling exactly. Any mismatch is an error (exit code 1). Parsing is heuristic: treat its
output as evidence to review, not as ground truth.
"""

import argparse
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

INDEX_PATH = Path(__file__).resolve().parent / "corpus_index.json"
LATIN_URL = "https://www.thelatinlibrary.com/spinoza.ethica{}.html"
ELWES_URL = "https://www.gutenberg.org/cache/epub/3800/pg3800.txt"
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def roman(s):
    total = 0
    for i, ch in enumerate(s):
        v = ROMAN[ch]
        total += -v if i + 1 < len(s) and ROMAN[s[i + 1]] > v else v
    return total


def download(src):
    src.mkdir(parents=True, exist_ok=True)
    targets = [(LATIN_URL.format(i), src / f"latin_{i}.html") for i in range(1, 6)]
    targets.append((ELWES_URL, src / "elwes_pg3800.txt"))
    for url, path in targets:
        req = urllib.request.Request(url, headers={"User-Agent": "ethics-structure-audit/1.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            path.write_bytes(r.read())
        print(f"saved {path} ({path.stat().st_size:,} bytes)")


def parse_latin(src):
    """Walk the bold labels of each Latin page. Propositions are 'PROPOSITIO N' or, in parts
    whose pages number them bare, a numeral equal to the next expected proposition."""
    out = {}
    stop = re.compile(r"(LEMMA|AXIOMA|POSTULAT|DEFINITIO|CAPUT|APPENDIX|AFFECTUUM)")
    for part in range(1, 6):
        raw = (src / f"latin_{part}.html").read_text(encoding="latin-1")
        labels = [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", m))).strip().rstrip(".:").strip().upper()
                  for m in re.findall(r"<b>(.*?)</b>", raw, flags=re.I | re.S)]
        cur, active, seq = 0, False, {}
        for lab in labels:
            if cur == 0 and lab != "PROPOSITIO I":
                continue
            m = re.fullmatch(r"(?:PROPOSITIO\s+)?([IVXLC]+)", lab)
            if m and roman(m.group(1)) == cur + 1:
                cur += 1
                seq[cur] = ""
                active = True
                continue
            if stop.match(lab):
                active = False
                continue
            if active and lab.startswith("COROLLARIUM"):
                seq[cur] += "c"
            elif active and lab.startswith("SCHOLIUM"):
                seq[cur] += "s"
        out[str(part)] = {"propositions": cur, "structure": {str(k): v for k, v in seq.items() if v}}
    return out


def parse_elwes(src):
    """Elwes marks propositions 'PROP. N.' and parts restart at I; 'Corollary' and 'Note' lines
    follow each demonstration. Lemmas, axioms, postulates and appendices end a proposition."""
    lines = (src / "elwes_pg3800.txt").read_text(encoding="utf-8").splitlines()
    parts, cur, last = [], None, 0
    stop = re.compile(r"^\s*(LEMMA|Lemma|AXIOM|POSTULATE|DEFINITION|APPENDIX|PREFACE|PART |\*\*\* END)")
    for ln in lines:
        m = re.match(r"^PROP\.\s+([IVXLC]+)\.", ln)
        if m:
            n = roman(m.group(1))
            if n == 1 or n < last:
                parts.append({})
            last, cur = n, n
            parts[-1][n] = ""
            continue
        if cur is None:
            continue
        if stop.match(ln):
            cur = None
            continue
        m = re.match(r"^(Corollary|Note)(?:\s+[IVX]+)?\.?\s*--", ln)
        if m:
            parts[-1][cur] += "c" if m.group(1) == "Corollary" else "s"
    return {str(i): {"propositions": max(p), "structure": {str(k): v for k, v in p.items() if v}}
            for i, p in enumerate(parts, 1)}


def compare(latin, elwes, index):
    """Strict, order-sensitive comparison. Returns (errors, notes).
    * Sources agree  -> the index must equal that exact sequence.
    * Sources differ -> a ruling must be recorded in provenance.adjudications, and the index
      must equal the ruling's exact sequence (a deleted or edited entry is caught here)."""
    adjudications = index.get("provenance", {}).get("adjudications", {})
    errors, notes = [], []
    for part in "12345":
        idx = index["ethics"][part]["structure"]
        ruled_here = {t.split("p", 1)[1] for t in adjudications if t.startswith(f"E{part}p")}
        props = set(latin[part]["structure"]) | set(elwes[part]["structure"]) | set(idx) | ruled_here
        for p in sorted(props, key=int):
            la = latin[part]["structure"].get(p, "")
            el = elwes[part]["structure"].get(p, "")
            ix = idx.get(p, "")
            tag = f"E{part}p{p}"
            entry = adjudications.get(tag)
            ruling = entry.get("ruling") if isinstance(entry, dict) else None
            if la == el:
                if ix != la:
                    errors.append(f"{tag}: both sources '{la or '-'}', index '{ix or '-'}'")
                elif entry is not None:
                    notes.append(f"{tag}: a ruling is recorded although the sources now agree")
            elif ruling is None:
                errors.append(f"{tag}: sources disagree (latin '{la or '-'}', elwes '{el or '-'}') and no ruling is recorded")
            elif ix != ruling:
                errors.append(f"{tag}: index '{ix or '-'}' does not match the recorded ruling '{ruling}'")
            else:
                notes.append(f"{tag}: sources disagree (latin '{la or '-'}', elwes '{el or '-'}'); index follows ruling '{ruling}'")
    return errors, notes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", type=Path, help="directory holding latin_1..5.html and elwes_pg3800.txt")
    ap.add_argument("--download", action="store_true", help="fetch the source files into SRC first")
    ap.add_argument("--json", action="store_true", help="print the Latin-derived structure and exit")
    args = ap.parse_args()
    if args.download:
        download(args.src)
        return 0
    latin = parse_latin(args.src)
    if args.json:
        print(json.dumps(latin, ensure_ascii=False, indent=2))
        return 0
    elwes = parse_elwes(args.src)
    index = json.loads(INDEX_PATH.read_text(encoding="utf-8"))
    for part in "12345":
        counts = (latin[part]["propositions"], elwes[part]["propositions"], index["ethics"][part]["propositions"])
        print(f"Part {part}: propositions latin/elwes/index = {counts}")
    errors, notes = compare(latin, elwes, index)
    print(f"\nErrors ({len(errors)}):")
    for line in errors:
        print("  " + line)
    print(f"\nNotes ({len(notes)}):")
    for line in notes:
        print("  " + line)
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main())
