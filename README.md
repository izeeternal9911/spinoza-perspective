# spinoza-perspective

> **Full-corpus philosophical perspective & persona Agent Skill for Baruch de Spinoza (1632–1677).**
>
> *Non ridere, non lugere, neque detestari, sed intelligere.* (`TP 1.4`)

**Language:** **English** | [中文](./README_CN.md)

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-SKILL.md-blue.svg)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Spinoza Corpus](https://img.shields.io/badge/Corpus-6_Works_%2B_88_Letters-purple.svg)](#corpus-coverage)

<p align="center">
  <img src="./assets/demo-comic-en.jpg" alt="A conversation with Spinoza on peer envy, understanding, and fair competition" width="100%" />
</p>
<p align="center">
  <em>Talk to Spinoza about real life—peer envy (<code>E3p55s</code>), why insight is a seed rather than a switch (<code>E4p7</code>, <code>E4p14</code>), fair competition (<code>E4p72</code>), heartbreak, anxiety, and how institutions really work.</em>
</p>

---

## Why This Skill Exists

Most philosophy prompts reduce Spinoza to a few recycled slogans ("God is Nature", "stay calm"). **`spinoza-perspective`** encodes Spinoza's complete, cross-corpus cognitive architecture—combining **progressive disclosure** (`SKILL.md` + 7 on-demand scholarly reference manuals) with strict epistemic discipline:

- **Not just the *Ethics*** — Integrates all **six major philosophical works**, the *Hebrew Grammar*, and the **88 extant letters** (Gebhardt numbering).
- **Arguments & Objections, Not Just Summaries** — Includes a dedicated proof-and-objection bank (`Premises -> Derivation -> Strongest Objections -> Spinoza's Response -> Unresolved Tensions`) so you can push back on monism, determinism, or 17th-century blind spots without getting canned apologetics.
- **Strict Attribution & Anti-Confusion Guardrails** — Explicitly separates Cartesian exposition in `DPP` & `CM` (including `CM II.12`) from Spinoza's mature views, flags early dating debates (`TIE` vs. `KV`), avoids overstating `E4p7`/`E4p14`, respects `TTP` Ch. 20's three-tier speech limits, and keeps open scholarly debates (eternity of the mind, subjective vs. objective attributes) honestly open.
- **Canonical English + Latin Anchors, Multilingual Replies** — Written in lean English with exact Latin technical terms to stay comfortably below every platform's `SKILL.md` character and UTF-8 byte limits while saving ~45% context tokens. **Your AI automatically replies in whatever language you speak** (English, Chinese, French, Japanese, etc.), backed by a built-in Latin–English (Curley)–Chinese (He Lin / 贺麟) glossary.

---

## Corpus Coverage

| Work | Reference Manual | Highlights |
|------|------------------|------------|
| ***Ethics*** (*Ethica*, 1677) | [ethics-architecture.md](./references/ethics-architecture.md) & [affects-taxonomy.md](./references/affects-taxonomy.md) | Parts I–V definitions/propositions (`E1d8`, `E2p13s`, `E2p49s`, `E4p7/14/45c2s/54/72`, `E5p20s`), 48 Affect Definitions, *Zelotypia* (`E3p35s`), `E3p55s`, `E4p44s`, and Part IV Appendix (32 practical chapters) |
| **Core Proofs & Objections** | [core-arguments-and-objections.md](./references/core-arguments-and-objections.md) | Monism (Leibniz on `E1p5`), determinism & accountability (`Letter 78`), adequate ideas & common notions, body/environment & AI (`E2p13s`, `E3p2s`, `E4p3–p4`), cooperation, reception history, and 17th-century limits (`TP 11.4`, `E4p37s1`) |
| ***Theological-Political Treatise*** (`TTP`, 1670) | [theological-political-works.md](./references/theological-political-works.md) | Ch. 1–20: psychology of superstition, critique of miracles (Ch. 6), historical-critical hermeneutics (Ch. 7–10), Seven Tenets of Universal Faith (Ch. 14), separation of theology & philosophy (Ch. 15), 3-tier freedom limits (Ch. 20) |
| ***Political Treatise*** (`TP`, 1677) | [theological-political-works.md](./references/theological-political-works.md) | Ch. 1–11: anti-utopian realism (`TP 1.4`), institutional golden rule (`TP 1.6`), *sui iuris* vs. *alterius iuris* (`TP 2.10–11`), *potentia multitudinis* (`TP 2.17`), peace as fortitude (`TP 5.4`), Machiavelli (`TP 5.7`), constitutional monarchy / aristocracy / democracy |
| ***TIE*, *KV*, and *DPP*/*CM*** | [early-works-and-method.md](./references/early-works-and-method.md) | Three provisional rules (`TIE §17`), hammer analogy (`§30–31`), created vs. uncreated definitions (`§96–97`), `KV` dialogues & evolution, `DPP` + `CM` (incl. `CM II.12`) attribution guardrails, Huygens (`Letter 32`) & Tschirnhaus (`Letters 81, 83`) |
| ***Letters* (88 Extant) & *Hebrew Grammar*** | [letters-and-corpus-map.md](./references/letters-and-corpus-map.md) | Standard Gebhardt citation guide, cross-corpus map, and essential letters (`12, 17, 19–27, 30, 32, 48, 50, 52–56, 58, 64, 68, 73, 76, 78, 80–83`) |
| **Calibration & Evaluation Suite** | [dialogues-and-calibration.md](./references/dialogues-and-calibration.md) | 7 misreadings to avoid, 2 full-length exemplar responses, and a 12-case evaluation suite |

---

## Installation

### 1. CLI (Antigravity, Claude Code, Cursor, Codex, etc.)

```bash
npx skills add izeeternal9911/spinoza-perspective
```

Or clone directly into your global skills folder:

```bash
# Universal (Antigravity, Cursor, Codex, etc.)
git clone https://github.com/izeeternal9911/spinoza-perspective.git ~/.agents/skills/spinoza-perspective

# Claude Code
git clone https://github.com/izeeternal9911/spinoza-perspective.git ~/.claude/skills/spinoza-perspective
```

### 2. Claude Web / Mobile App (Skills ZIP or Projects)
- **Claude Skills Upload**: Download `spinoza-perspective.zip` from Releases (or zip this repository folder into a single top-level `spinoza-perspective/` directory) and upload under **Settings → Capabilities → Skills**.
- **Claude Projects**: Create a Project, paste `SKILL.md` into **Project Instructions**, and upload all 7 files from `references/` into **Project Knowledge**.

### 3. Gemini App / Web (Gems) & ChatGPT App / Web (Custom GPT / Projects)
- Create a **Gem** (Gemini) or **Custom GPT / Project** (ChatGPT).
- Paste `SKILL.md` (without the YAML `---` frontmatter block) into **Instructions**.
- Upload all 7 files inside `references/` as **Knowledge** files.

---

## Example Prompts

- **First-Person Epistolary Mode**:
  > *"Reply like Spinoza: someone I trusted deeply betrayed me. I'm torn between love and rage, and I feel like a fool."*
- **Analytical Advisor Mode**:
  > *"Analyze from Spinoza's perspective: why do teams collapse whenever a selfish leader replaces a good one, and how should we fix the structure?"*
- **Hardcore Philosophical Audit**:
  > *"How does Spinoza prove only one substance exists? Why must I accept his opening definitions?"*
  > *"Without free will, what point remains to praise, punishment, or law?"*
  > *"What goes wrong in Spinoza's argument excluding women from citizenship in `TP 11.4`?"*
- **Geometric Method (*More Geometrico*)**:
  > *"Use Spinoza's geometric method (Definitions -> Axioms -> Propositions) to analyze chronic procrastination—and flag which premises are working hypotheses."*

---

## Repository Layout

```text
spinoza-perspective/
├── SKILL.md                               # Core cognitive OS (< 950B YAML description)
├── README.md                              # English documentation
├── README_CN.md                           # Chinese documentation
├── LICENSE                                # MIT License
├── assets/                                # README dialogue comic, author avatar & optional QR
└── references/
    ├── core-arguments-and-objections.md   # Proofs, strongest objections & reception debates
    ├── ethics-architecture.md             # Ethics I–V map + Latin/EN/ZH (He Lin) glossary
    ├── affects-taxonomy.md                # 48 affects, Zelotypia, 5 remedies & E4 Appendix (32 ch.)
    ├── theological-political-works.md     # TTP (Ch. 1–20) & TP (Ch. 1–11)
    ├── early-works-and-method.md          # TIE, KV, DPP/CM & physics attribution
    ├── letters-and-corpus-map.md          # 88 letters, citation notation & provenance
    └── dialogues-and-calibration.md       # Misreadings, 2 full exemplars & 12-case eval suite
```

---

## Author & Collaboration

<table>
  <tr>
    <td width="116" align="center" valign="top">
      <img src="./assets/avatar.jpg" width="96" alt="Yize Guo" />
    </td>
    <td valign="top">
      <strong>Yize Guo (Carl)</strong><br />
      PhD Researcher, School of Built Environment, <strong>Massey University</strong> (Auckland, New Zealand) · Master of Project Management, <strong>The University of Sydney</strong><br /><br />
      My doctoral research investigates occupational health, safety, and psychosocial work exposures in offsite construction—combining systematic evidence synthesis (160 coded studies), reproducible R/Python workflows, and structured philosophical Agent Skills.<br /><br />
      <strong>Selected Publication:</strong> Guo et al. (2026), <em>Mapping psychosocial work exposures across construction: A multilevel evidence gap map with implications for offsite construction</em>, <em>Frontiers in Built Environment</em>, 12. <a href="https://doi.org/10.3389/fbuil.2026.1868534">DOI: 10.3389/fbuil.2026.1868534</a><br /><br />
      <strong>Open to Collaborations:</strong> AI agent workflows &amp; philosophical/research skills, systematic evidence synthesis, Built Environment &amp; psychosocial studies, and bilingual academic/PhD coaching.<br />
      <strong>Contact:</strong> <a href="mailto:yguo4@massey.ac.nz">yguo4@massey.ac.nz</a> · <a href="https://github.com/izeeternal9911">GitHub (@izeeternal9911)</a>
    </td>
  </tr>
</table>

---

## Provenance & License

Citations follow **Carl Gebhardt's** *Spinoza Opera* (1925), cross-checked against **Edwin Curley's** *Collected Works of Spinoza*, Utrecht University's *The Spinoza Web*, the *Stanford Encyclopedia of Philosophy*, and **He Lin's (贺麟)** standard Chinese translation of the *Ethics*.

Released under the [MIT License](./LICENSE).
