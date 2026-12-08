#!/usr/bin/env python3
"""
Structural validator for spinoza-perspective.
Zero external dependencies (Python 3 stdlib only).

Checks:
1. SKILL.md YAML frontmatter: name <= 64 chars (lowercase+hyphens), description <= 1024 chars AND <= 1024 UTF-8 bytes, no XML tags.
2. manifest.yaml: every declared path exists, zero '#anchor' fragments.
3. Markdown relative links resolve on disk, and every GFM table has consistent columns (no stray rows).
4. Per-file byte budgets (keeping workflows & glossary genuinely lean).
5. Structural citation verification against scripts/corpus_index.json:
   - Ethics: parts, definitions, axioms, postulates, propositions, prefaces, appendices,
     and the exact corollary/scholium sequence of each proposition (c, c2, s, s2, cs, c2s ...).
   - Ranges (E4p3–p4, E5p21–23, Letters 80–83, TP 2.10–11, TIE §96–97) and slash lists
     (E4p7/14/45c2s, TP 1.4/1.6) are checked at both ends / every item.
   - TP chapters & sections, TTP chapters, TIE sections, CM parts/chapters, Gebhardt letter numbers.
   Limits: this proves a coordinate EXISTS. It cannot prove that what the text attributes to it is
   what Spinoza wrote there; that still needs human review.
6. Banned misquotes & privacy leak guardrails.
7. evals/evals.json & agents/openai.yaml sanity checks.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = Path(__file__).resolve().parent / "corpus_index.json"

BUDGETS = {
    "SKILL.md": 22_000,
    "references/qa-contract.md": 5_000,
    "references/glossary-zh.md": 4_500,
    "workflow_max": 3_000,
}

# Known historical errors or personal leaks that must never creep back in.
BANNED_SUBSTRINGS = [
    "/Users/",
    "C:\\Users\\",
    "84 extant",
    "84封存世",
    "+64 22",
    "018 6426",
]

# Phrases allowed only inside negative-example / QA warning tables.
CONTEXT_SENSITIVE_BANNED = [
    ("chiliagon", {"references/qa-contract.md"}),
    ("slaughterhouse", {"references/qa-contract.md", "evals/evals.json"}),
]

DASH = r"\s*[–-]\s*"

# --- Ethics -----------------------------------------------------------------

# One coordinate after the first: optional part, then a full coordinate, a bare number
# (same kind as the previous item), or a bare suffix such as s2 / c2s (same proposition).
ETHICS_ITEM = r"(?:E[1-5])?(?:pref|app|post\d+|d\d+|a\d+|p\d+[cs\d]*|\d+[cs\d]*|[cs]\d*(?:s\d*)?)"
ETHICS_RE = re.compile(
    r"\bE([1-5])(pref|app|d\d+|a\d+|post\d+|p\d+[cs\d]*)"  # first coordinate
    r"((?:(?:" + DASH + r"|/)" + ETHICS_ITEM + r")*)"  # any chain of ranges (–) and lists (/)
)
# Anything glued to the end of a match that the grammar did not consume is reported,
# so that a half-parsed citation (E1p8s1–s99x, E4p7z) can never pass silently.
ETHICS_TRAILING_RE = re.compile(r"[A-Za-z0-9]|[–/-][A-Za-z0-9]")


def load_index():
    return json.loads(INDEX_PATH.read_text(encoding="utf-8"))


def allowed_prop_suffixes(seq):
    """Valid citation suffixes for a proposition whose post-demonstration sequence is `seq`
    (e.g. 'sccs' for E4p45: scholium, corollary 1, corollary 2, scholium after corollary 2)."""
    n_c, n_s = seq.count("c"), seq.count("s")
    allowed = {""}
    if n_c == 1:
        allowed |= {"c", "c1"}
    elif n_c > 1:
        allowed |= {f"c{i}" for i in range(1, n_c + 1)}
    if n_s >= 1:
        allowed.add("s")  # the first (or only) scholium, by common convention
    if n_s >= 2:
        allowed |= {f"s{i}" for i in range(1, n_s + 1)}
    k = 0
    for ch in seq:
        if ch == "c":
            k += 1
        elif ch == "s" and k >= 1:
            allowed.add(f"c{k}s")
            if n_c == 1:
                allowed.add("cs")
    return allowed


def validate_ethics_coord(part, rest, idx):
    """Validate one Ethics coordinate such as part='4', rest='p45c2s'. Returns an error string or None."""
    tok = f"E{part}{rest}"
    pinfo = idx["ethics"][part]
    if rest == "pref":
        return None if pinfo["has_preface"] else f"{tok}: Ethics Part {part} has no Preface."
    if rest == "app":
        return None if pinfo["has_appendix"] else f"{tok}: Ethics Part {part} has no Appendix."
    m = re.fullmatch(r"(d|a|post)(\d+)", rest)
    if m:
        kind, n = m.group(1), int(m.group(2))
        key, label = {"d": ("definitions", "definitions"), "a": ("axioms", "axioms"),
                      "post": ("postulates", "postulates")}[kind]
        return None if 1 <= n <= pinfo[key] else f"{tok}: Part {part} has {pinfo[key]} {label}."
    m = re.fullmatch(r"p(\d+)([cs\d]*)", rest)
    if not m:
        return f"Unrecognized Ethics notation: {tok}"
    prop, suffix = int(m.group(1)), m.group(2)
    if not (1 <= prop <= pinfo["propositions"]):
        return f"{tok}: Part {part} has {pinfo['propositions']} propositions."
    seq = pinfo["structure"].get(str(prop), "")
    if suffix not in allowed_prop_suffixes(seq):
        shape = seq or "no corollary or scholium"
        return f"{tok}: E{part}p{prop} structure is '{shape}' (c=corollary, s=scholium)."
    return None


def _kind(rest):
    return re.match(r"(pref|app|post|d|a|p)", rest).group(1)


def resolve_ethics_item(prev_part, prev_rest, item):
    """Turn a chained item ('14', 'p99', 's2', 'E3p2s', 'd6') into (part, rest) using the
    previous coordinate for whatever the item leaves implicit. Returns (part, rest, error)."""
    m = re.match(r"E([1-5])(.*)", item)
    part, body = (m.group(1), m.group(2)) if m else (prev_part, item)
    if body[0].isdigit():
        return part, _kind(prev_rest) + body, None
    if body[0] in "cs":
        base = re.match(r"p\d+", prev_rest)
        if not base or m:
            return part, body, f"suffix '{body}' must follow a proposition"
        return part, base.group(0) + body, None
    return part, body, None


def validate_ethics_match(m, idx, text=""):
    """Validate a full ETHICS_RE match: the first coordinate, every chained range end (–) and
    list item (/), range order, and anything left unparsed right after the match.
    Returns (coords, errors)."""
    part, rest = m.group(1), m.group(2)
    coords, errors = [f"E{part}{rest}"], []
    err = validate_ethics_coord(part, rest, idx)
    if err:
        errors.append(err)
    for sep, item in re.findall(r"(" + DASH + r"|/)(" + ETHICS_ITEM + r")", m.group(3)):
        new_part, new_rest, err = resolve_ethics_item(part, rest, item)
        tok = f"E{new_part}{new_rest}"
        coords.append(tok)
        if err:
            errors.append(f"E{part}{rest}{sep.strip()}{item}: {err}")
            continue
        err = validate_ethics_coord(new_part, new_rest, idx)
        if err:
            errors.append(err)
        if sep.strip() in "–-" and new_part == part:
            a = re.match(r"p(\d+)", rest)
            b = re.match(r"p(\d+)", new_rest)
            if a and b and int(b.group(1)) < int(a.group(1)):
                errors.append(f"E{part}{rest}–{new_rest}: descending range")
        part, rest = new_part, new_rest
    tail = text[m.end():m.end() + 2]
    if ETHICS_TRAILING_RE.match(tail):
        errors.append(f"{m.group(0)}{tail}…: unsupported or partly unparsed citation notation")
    return coords, errors


# --- Other works ------------------------------------------------------------

def expand_numbers(spec):
    """'12, 17, 19–27, 30' -> [12, 17, 19, 27, 30] (range ends only) plus range-order errors."""
    nums, errors = [], []
    for a, b in re.findall(r"(\d+)(?:" + DASH + r"(\d+))?", spec):
        nums.append(int(a))
        if b:
            nums.append(int(b))
            if int(b) <= int(a):
                errors.append(f"descending range {a}–{b}")
    return nums, errors


LETTERS_RE = re.compile(r"\bLetters?\s+(\d+(?:" + DASH + r"\d+)?(?:\s*(?:,|and|&)\s*\d+(?:" + DASH + r"\d+)?)*)")
TP_SEC_RE = re.compile(r"\bTP[`*]*\s+(\d+\.\d+(?:" + DASH + r"\d+(?:\.\d+)?)?(?:\s*/\s*\d+\.\d+(?:" + DASH + r"\d+(?:\.\d+)?)?)*)")
TP_CH_RE = re.compile(r"\bTP[`*]*\s+Ch\.\s*(\d+)(?:" + DASH + r"(\d+))?")
TTP_RE = re.compile(r"(?:[`*]*\bTTP[`*]*)\s+(?:Ch\.\s*|第\s*)(\d+)(?:" + DASH + r"(\d+))?")
TIE_RE = re.compile(r"\bTIE[`*]*\s+(§\d+(?:" + DASH + r"\d+)?(?:\s*/\s*§\d+(?:" + DASH + r"\d+)?)*)")
CM_RE = re.compile(r"\bCM[`*]*\s+(I{1,2})\.(\d+)\b")


def check_tp_items(spec, idx):
    errors, coords = [], []
    for item in re.split(r"\s*/\s*", spec):
        m = re.fullmatch(r"(\d+)\.(\d+)(?:" + DASH + r"(\d+)(?:\.(\d+))?)?", item.strip())
        if not m:
            continue
        ch, sec = m.group(1), int(m.group(2))
        ends = [(ch, sec)]
        if m.group(3):
            ends.append((m.group(3), int(m.group(4))) if m.group(4) else (ch, int(m.group(3))))
        for c, s in ends:
            coords.append(f"TP {c}.{s}")
            max_s = idx["tp_chapters"].get(c, 0)
            if not (1 <= s <= max_s):
                errors.append(f"Invalid TP citation: TP {c}.{s} (Ch. {c} has {max_s} sections).")
    return coords, errors


def scan_text(txt, idx):
    """Return ({work: [coordinates...]}, [errors]) for one document."""
    found = {k: [] for k in ("Ethics", "TP", "TTP", "TIE", "CM", "Letters")}
    errors = []

    for m in ETHICS_RE.finditer(txt):
        coords, errs = validate_ethics_match(m, idx, txt)
        found["Ethics"].extend(coords)
        errors.extend(errs)

    for m in TP_SEC_RE.finditer(txt):
        coords, errs = check_tp_items(m.group(1), idx)
        found["TP"].extend(coords)
        errors.extend(errs)
    n_ch = len(idx["tp_chapters"])
    for m in TP_CH_RE.finditer(txt):
        for ch in filter(None, m.groups()):
            found["TP"].append(f"TP Ch. {ch}")
            if not (1 <= int(ch) <= n_ch):
                errors.append(f"Invalid TP chapter: TP Ch. {ch}.")

    for m in TTP_RE.finditer(txt):
        for ch in filter(None, m.groups()):
            found["TTP"].append(f"TTP Ch. {ch}")
            if not (1 <= int(ch) <= idx["ttp_chapters"]):
                errors.append(f"Invalid TTP chapter: TTP Ch. {ch}.")

    for m in TIE_RE.finditer(txt):
        nums, errs = expand_numbers(m.group(1))
        errors.extend(f"TIE {e}" for e in errs)
        for n in nums:
            found["TIE"].append(f"TIE §{n}")
            if not (1 <= n <= idx["tie_sections"]):
                errors.append(f"Invalid TIE section: TIE §{n}.")

    for part, ch in CM_RE.findall(txt):
        found["CM"].append(f"CM {part}.{ch}")
        if not (1 <= int(ch) <= idx["cm_chapters"].get(part, 0)):
            errors.append(f"Invalid CM citation: CM {part}.{ch}.")

    max_letter = idx["letters"]["max_gebhardt_number"]
    for m in LETTERS_RE.finditer(txt):
        nums, errs = expand_numbers(m.group(1))
        errors.extend(f"Letters {e}" for e in errs)
        for n in nums:
            found["Letters"].append(f"Letter {n}")
            if not (1 <= n <= max_letter):
                errors.append(f"Letter number out of Gebhardt range: Letter {n}.")

    return found, errors


# --- Repository checks -------------------------------------------------------

def check_frontmatter(errors):
    skill_md = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", skill_md, re.S)
    if not m:
        errors.append("SKILL.md missing YAML frontmatter block.")
        return
    fm = m.group(1)
    name = None
    nm = re.search(r"^name:\s*(.+)$", fm, re.M)
    if not nm:
        errors.append("SKILL.md frontmatter missing 'name'.")
    else:
        name = nm.group(1).strip()
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,62}[a-z0-9]?", name) or len(name) > 64:
            errors.append(f"Invalid skill name {name!r} (must be lowercase/hyphens, <=64 chars).")

    dm = re.search(r"^description:\s*\|\n(.*)", fm, re.M | re.S)
    if not dm:
        errors.append("SKILL.md frontmatter missing multiline 'description: |'.")
    else:
        desc = "\n".join(l[2:] if l.startswith("  ") else l for l in dm.group(1).splitlines()).strip()
        if not desc:
            errors.append("SKILL.md description is empty.")
        if len(desc) > 1024:
            errors.append(f"SKILL.md description exceeds 1024 chars ({len(desc)}).")
        if len(desc.encode("utf-8")) > 1024:
            errors.append(f"SKILL.md description exceeds 1024 UTF-8 bytes ({len(desc.encode('utf-8'))}).")
        if re.search(r"<[^>]+>", desc):
            errors.append("SKILL.md description must not contain XML tags.")
        print(f"[OK] SKILL.md frontmatter: name={name!r}, desc={len(desc)} chars / {len(desc.encode('utf-8'))} bytes")


def check_manifest(errors):
    mf_path = ROOT / "manifest.yaml"
    if not mf_path.exists():
        errors.append("manifest.yaml not found.")
        return
    txt = mf_path.read_text(encoding="utf-8")
    if re.search(r"\.md#", txt):
        errors.append("manifest.yaml contains '.md#' anchor fragment; use standalone files.")
    paths = re.findall(r"(?:SKILL\.md|(?:references|workflows|evals|agents)/[A-Za-z0-9._/-]+)", txt)
    seen = sorted(set(paths))
    for rel in seen:
        if not (ROOT / rel).exists():
            errors.append(f"manifest.yaml references missing path: {rel}")
    print(f"[OK] manifest.yaml: verified {len(seen)} file paths, zero anchor fragments")


def check_budgets(errors):
    for rel, limit in BUDGETS.items():
        if rel == "workflow_max":
            continue
        p = ROOT / rel
        if p.exists():
            sz = p.stat().st_size
            if sz > limit:
                errors.append(f"File {rel} exceeds byte budget ({sz} > {limit} bytes).")
    wf_dir = ROOT / "workflows"
    if wf_dir.is_dir():
        for wf in sorted(wf_dir.glob("*.md")):
            sz = wf.stat().st_size
            if sz > BUDGETS["workflow_max"]:
                errors.append(f"Workflow {wf.relative_to(ROOT)} exceeds budget ({sz} > {BUDGETS['workflow_max']} bytes).")
    print("[OK] Byte budgets checked for SKILL.md, qa-contract.md, glossary-zh.md, and workflows/*.md")


def iter_repo_files(suffixes):
    for f in sorted(ROOT.rglob("*")):
        if ".git" in f.parts or f.is_dir() or f.suffix not in suffixes:
            continue
        yield f


def check_markdown_links(errors):
    checked = 0
    for md in iter_repo_files({".md"}):
        txt = md.read_text(encoding="utf-8")
        for target in re.findall(r"\]\((\.\.?/[^)#]+)", txt):
            checked += 1
            if not (md.parent / target).resolve().exists():
                errors.append(f"Broken link in {md.relative_to(ROOT)}: {target}")
        for target in re.findall(r'src="(\.\.?/[^"]+)"', txt):
            checked += 1
            if not (md.parent / target).resolve().exists():
                errors.append(f"Broken image src in {md.relative_to(ROOT)}: {target}")
    print(f"[OK] Verified {checked} relative Markdown/HTML links")


SEPARATOR_RE = re.compile(r"^\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)*\|?\s*$")


def count_cells(line):
    """Cells in a GFM table row: unescaped pipes split cells (GFM ignores backticks here)."""
    body = line.strip()
    pipes = len(re.findall(r"(?<!\\)\|", body))
    return pipes - (1 if body.startswith("|") else 0) + (0 if body.endswith("|") else 1)


def check_table_text(text):
    """Return errors for broken GFM tables: rows whose cell count differs from the header,
    a header without a separator line, or a stray separator line outside any table."""
    errors, in_code, block = [], False, []
    lines = text.splitlines() + [""]

    def flush(block):
        if not block:
            return
        (n0, header), rest = block[0], block[1:]
        if not rest or not SEPARATOR_RE.match(rest[0][1]):
            errors.append(f"line {n0}: table header without a separator line")
            return
        want = count_cells(header)
        for n, row in rest:
            got = count_cells(row)
            if got != want:
                errors.append(f"line {n}: table row has {got} cells, header has {want}")

    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        if in_code:
            flush(block); block = []
            continue
        if line.lstrip().startswith("|"):
            block.append((n, line))
            continue
        flush(block); block = []
        if SEPARATOR_RE.match(line) and "|" in line:
            errors.append(f"line {n}: stray table separator outside a table")
    return errors


def check_markdown_tables(errors):
    count = 0
    for md in iter_repo_files({".md"}):
        count += 1
        rel = md.relative_to(ROOT)
        errors.extend(f"[{rel}] {e}" for e in check_table_text(md.read_text(encoding="utf-8")))
    print(f"[OK] Markdown table structure checked in {count} files")


def check_citations(idx, errors):
    totals = {k: [] for k in ("Ethics", "TP", "TTP", "TIE", "CM", "Letters")}
    for f in iter_repo_files({".md", ".json", ".yaml"}):
        if f.name == "corpus_index.json" or "eval-runs" in f.parts:
            continue  # raw model transcripts are evidence, not skill content
        rel = str(f.relative_to(ROOT))
        found, errs = scan_text(f.read_text(encoding="utf-8"), idx)
        for k, v in found.items():
            totals[k].extend(v)
        errors.extend(f"[{rel}] {e}" for e in errs)
    summary = ", ".join(f"{k}={len(v)} ({len(set(v))} unique)" for k, v in totals.items())
    print(f"[OK] Citation coordinates scanned (occurrences, unique): {summary}")


def check_banned_and_configs(errors):
    for f in iter_repo_files({".md", ".json", ".yaml"}):
        rel = str(f.relative_to(ROOT))
        if rel.startswith("scripts/"):
            continue
        txt = f.read_text(encoding="utf-8")
        for bad in BANNED_SUBSTRINGS:
            if bad in txt:
                errors.append(f"[{rel}] Contains banned string: {bad!r}")
        for bad, allowed in CONTEXT_SENSITIVE_BANNED:
            if bad in txt and rel not in allowed and "eval-runs" not in f.parts:
                errors.append(f"[{rel}] Contains misquote/disallowed term: {bad!r}")

    eval_path = ROOT / "evals/evals.json"
    if not eval_path.exists():
        errors.append("evals/evals.json missing.")
    else:
        data = json.loads(eval_path.read_text(encoding="utf-8"))
        cases = data.get("cases", [])
        if len(cases) < 10:
            errors.append(f"evals/evals.json has too few cases ({len(cases)}).")
        ids = [c["id"] for c in cases]
        if len(ids) != len(set(ids)):
            errors.append("Duplicate eval case IDs in evals/evals.json.")
        print(f"[OK] evals/evals.json: {len(cases)} evaluation cases")

    oai = ROOT / "agents/openai.yaml"
    if not oai.exists():
        errors.append("agents/openai.yaml missing.")
    else:
        otxt = oai.read_text(encoding="utf-8")
        for key in ("display_name:", "short_description:", "default_prompt:"):
            if key not in otxt:
                errors.append(f"agents/openai.yaml missing required field {key}")
        print("[OK] agents/openai.yaml verified")


def main():
    errors = []
    idx = load_index()
    check_frontmatter(errors)
    check_manifest(errors)
    check_budgets(errors)
    check_markdown_links(errors)
    check_markdown_tables(errors)
    check_citations(idx, errors)
    check_banned_and_configs(errors)

    if errors:
        print("\n[FAIL] Validation errors found:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)

    print("\n[PASS] All spinoza-perspective structural, citation, and packaging checks passed.")


if __name__ == "__main__":
    main()
