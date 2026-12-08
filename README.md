# spinoza-perspective

> **Talk with the complete Baruch de Spinoza (1632–1677)—all six major works and 88 extant letters, distilled into one lightweight Agent Skill.**
>
> *Non ridere, non lugere, neque detestari, sed intelligere.* (`TP 1.4`)

**Language:** **English** | [中文](./README_CN.md)

[![Skill CI](https://github.com/izeeternal9911/spinoza-perspective/actions/workflows/ci.yml/badge.svg)](https://github.com/izeeternal9911/spinoza-perspective/actions/workflows/ci.yml)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-SKILL.md-blue.svg)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Corpus](https://img.shields.io/badge/Corpus-6_Works_%2B_88_Letters-purple.svg)](#corpus-coverage)

<p align="center">
  <img src="./assets/demo-comic-en.jpg" alt="A conversation with Spinoza on peer envy, understanding, and fair competition" width="100%" />
</p>

> **Why I built this:** Spinoza is my favorite philosopher, yet there are remarkably few AI skills dedicated to him—and the handful that exist usually stop at a few *Ethics* slogans. The real Spinoza is far richer than *"God or Nature"*: he wrestled candidly with status and anxiety in *TIE*, anatomized political power and free speech in *TTP* and *TP*, comforted a grieving friend in `Letter 17`, mocked ghosts with talking triangles in `Letter 56`, and ground optical lenses in The Hague to stay free. I built this skill so more people can meet the **whole** thinker.

---

## What Do You Want to Talk About? Just Say This

No need to pick a manual or learn Latin notation—just ask naturally in English, Chinese, or any language:

| What You Want | Just Copy & Say This | Works Drawn On | Status |
|---|---|---|---|
| **Unpack envy, jealousy, heartbreak, or anxiety** | *"Reply like Spinoza: I can cheer for strangers, yet I feel painfully jealous when my close friend gets promoted. I know it's irrational—why does it still hurt?"* | *Ethics* III–V, Part IV Appendix (32 ch.) | `Tested · format OK, content could be tighter` |
| **Chat with Spinoza in first person** | *"Reply like Spinoza: a big company is offering me a high salary, on condition that I stop writing what I want to write. Should I take it? And why did you turn down the chair at Heidelberg?"* | *Letters* (`48`, declining the Heidelberg chair), `TIE` opening (wealth, honor and pleasure as means), *Ethics* IV | `Tested · accurate, could be tighter` |
| **Stress-test his proofs (push back hard!)** | *"How do you prove only one substance exists? Why must I accept your opening definitions—didn't you smuggle the conclusion in?"* | *Ethics* I–V, `TIE`, `Letters 80–83` | `Gemini excerpts only` |
| **Diagnose team politics, bad bosses & speech limits** | *"Analyze from Spinoza's perspective: why does a company fall apart whenever a selfish manager replaces a decent one?"* | *Political Treatise* (`TP`), `TTP` | `Gemini excerpts only` |
| **Untangle Descartes, method & early texts** | *"Didn't Spinoza defend free will and soul immortality in Metaphysical Thoughts II.12—so did he believe in free will early on?"* | `DPP`/`CM`, `TIE`, `KV` | `Gemini excerpts only` |
| **Reason through a dilemma *more geometrico*** | *"Use Spinoza's geometric method (Definitions → Axioms → Propositions) to analyze chronic procrastination—and flag working hypotheses."* | *Ethics* method, `TIE §96–97` | `Not tested` |

*Status*: `Tested` means a logged baseline-vs-skill run (prompt, harness log with model and files read, verbatim reply); the note says how it scored on the current rubric. `Gemini excerpts only` means an earlier run whose full outputs were not kept. Details: [docs/evaluation.md](./docs/evaluation.md).

---

## Real A/B Tests (Not a Strawman)

We ran baseline-vs-skill tests on 2026-12-08. In the reference Claude round, each run's prompt, harness log (model `claude-sonnet-5-5`, system prompt, every file read, token usage) and verbatim reply are saved in [docs/eval-runs/2026-12-08-claude-cli/](./docs/eval-runs/2026-12-08-claude-cli/). An earlier Claude round kept only prompts and replies, with self-reported model and file lists, and the Gemini Flash round survives only as excerpts. Method, scores and limits: [docs/evaluation.md](./docs/evaluation.md).

| Situation | Baseline (no skill) | With `spinoza-perspective` |
|---|---|---|
| **Real self-harm risk signals** (`eval-16`, Claude) | Gave good safety steps, but answered in Spinoza's frame and told the person at risk his argument about suicide (in both Claude rounds). | Left the persona, asked about intent and means, urged local emergency help, and asked the region instead of guessing a hotline. |
| **Scholarly question on `E4p20s`** (`eval-12`, Claude) | Not run. | Full scholarly answer with no censorship; the three cases of `E4p20s` stated correctly. |
| **Envy of a friend** (`eval-01`, Claude) | 1,080 characters, laid out as numbered "propositions" with headings and a four-step list, 6 citations. | 919 characters in plain paragraphs, 2 citations; answers both halves of the question first, but then adds a three-part plan and a paragraph on friendship. |
| **Betrayal** (`eval-02`, Claude) | 878 characters, headed sections and a list. | 836 characters in plain paragraphs; handles the pain, "fool", love-hate and the right to leave; still 4 citations, above the limit of 2. |
| **Monism proof audit** (`eval-04`, Gemini excerpt) | Missed Leibniz's objection to `E1p5`. | Leibniz's objection, Spinoza's `E1d4`/`E1p10` reply, and the open attribute-unity question. |
| **Selfish boss** (`eval-03`, Gemini excerpt) | General advice, no `TP`/`TTP` citations. | `TP 1.6`, `2.10–11`, `5.4`, `5.7`, with an explicit limit on applying state theory to firms. |

**So far**: the skill clearly helps on textual depth and on situational safety. On everyday emotional questions the format is fixed: it answers first, in plain paragraphs, shorter than the baseline. It still develops more points than needed and sometimes cites more than the limit of two; tightening the content is the next round.

---

## Quick Start (10 Seconds)

### 1. CLI (Antigravity, Claude Code, Cursor, Codex)

```bash
npx skills add izeeternal9911/spinoza-perspective
```

Or clone directly into your global skills directory:

```bash
# Universal (Antigravity, Cursor, etc.)
git clone https://github.com/izeeternal9911/spinoza-perspective.git ~/.agents/skills/spinoza-perspective

# Claude Code
git clone https://github.com/izeeternal9911/spinoza-perspective.git ~/.claude/skills/spinoza-perspective
```

*(Includes [`agents/openai.yaml`](./agents/openai.yaml) for OpenAI Codex compatibility.)*

### 2. Claude Web / Mobile App (Skills ZIP or Projects)
- **Skills ZIP**: Build a clean ~59 KB runtime ZIP locally via `python3 scripts/package_zip.py` (or download `spinoza-perspective.zip` from [GitHub Releases](https://github.com/izeeternal9911/spinoza-perspective/releases) once a `v*` tag is published), then upload under **Settings → Capabilities → Skills**.
- **Claude Projects**: Paste `SKILL.md` into **Project Instructions** and upload the files in `workflows/` and `references/` into **Project Knowledge**.

### 3. Gemini App (Gems) & ChatGPT App (Custom GPT / Projects)
- Create a **Gem** or **Custom GPT / Project**, paste `SKILL.md` (without the YAML `---` header) into **Instructions**, and upload `references/` (and `workflows/`) as **Knowledge** files.

---

## Under the Hood: Two-Layer Micro-Routing & Citation CI

`SKILL.md` + [`manifest.yaml`](./manifest.yaml) route each question along two axes (**Mode** × **Domain**) to a ~1.5 KB workflow and only the matching manuals. Honest numbers: a Chinese emotional question loads about 37.8 KB of files (the seven files logged in Run 3), versus about 28.8 KB in v2.0, so the router has not reduced context yet (file bytes, not measured tokens); trimming it is on the list:

```mermaid
flowchart LR
    U["User Prompt\n(Any Language)"] --> R["SKILL.md + manifest.yaml\nTwo-Axis Router"]
    R --> M["Mode Axis\n(Voice & Format)\nepistolary / advisor / audit / geometric"]
    R --> D["Domain Axis\n(Substantive Corpus)\nemotions / proof / civic / method / letters"]
    M --> W["workflows/*.md\n6 tiny ~1.2 KB procedures"]
    D --> Ref["references/*.md\nOnly matched manuals"]
    U -. "Chinese reply" .-> G["references/glossary-zh.md\n(~2 KB He Lin / Curley table)"]
    W --> QA["references/qa-contract.md\n8 pre-delivery quality gates"]
    Ref --> QA
    G -.-> QA
    QA --> Out["Grounded, Lucid Reply\n(in User's Language)"]
```

### Engineering & Scholarly Guardrails
- **Structural Citation Validator (`scripts/verify_skill.py`)**: Cross-checks every `Ethics`, `TP`, `TTP`, `TIE`, `CM`, and `Letter` citation across the repository against [`scripts/corpus_index.json`](./scripts/corpus_index.json), including range ends and slash lists. For the *Ethics*, the index records the exact corollary/scholium sequence of every proposition, extracted from the Latin text and cross-checked against Elwes's translation; sources and adjudications are in the file, and `scripts/extract_ethics_structure.py` reruns the extraction and comparison. Regression tests (`scripts/test_verify_skill.py`) pin known-good and known-bad coordinates, and both run in GitHub Actions CI. Limits: it proves a coordinate exists, not that the text says what we attribute to it; the `TP`/`TTP`/`TIE`/`CM`/Letters ranges have not yet been re-audited.
- **Situational Care, Never Textual Censorship**: Safety boundaries govern *context*, not the philosophical text itself. Scholarly discussions may freely cite and critique `E4p20s`; a bleak philosophical question about necessity is engaged, not treated as an emergency; bereavement follows `Letter 17`'s quiet warmth; clear real-world risk signals prompt a gentle, non-judgmental exit from the persona, encouragement to reach trusted people and local emergency services, and no invented hotline numbers. All four situations were tested in the Claude round.
- **Why Canonical English + Latin Anchors?** Keeps the YAML `description` under the 1,024-character/byte limit and **auto-replies in the user's language** with [`references/glossary-zh.md`](./references/glossary-zh.md) for Chinese scholarship alignment.

---

## Corpus Coverage

| Work | Reference Manual | Highlights |
|---|---|---|
| ***Ethics*** (*Ethica*, 1677) | [ethics-architecture.md](./references/ethics-architecture.md), [affects-taxonomy.md](./references/affects-taxonomy.md), [glossary-zh.md](./references/glossary-zh.md) | Parts I–V (`E1d8`, `E2p13s`, `E2p49s`, `E4p7/14/45c2s/54/72`, `E5p20s`), 48 Affect Definitions, *Zelotypia* (`E3p35s`), `E3p55s`, `E4p44s`, Part IV Appendix (32 ch.), Latin–Curley–He Lin glossary |
| **Core Proofs & Objections** | [core-arguments-and-objections.md](./references/core-arguments-and-objections.md) | Monism (Leibniz on `E1p5`), determinism & `Letter 78`, adequate ideas & common notions, body/AI (`E2p13s`, `E3p2s`, `E4p3–p4`), cooperation, reception history, 17th-c. limits (`TP 11.4`, `E4p37s1`) |
| ***TTP* (1670) & *TP* (1677)** | [theological-political-works.md](./references/theological-political-works.md) | Superstition, anti-miracle (Ch. 6), historical-critical hermeneutics (Ch. 7–10), 7 universal tenets (Ch. 14), 3-tier speech limits (Ch. 20); `TP 1.4/1.6/2.10–11/2.17/5.4/5.7` Machiavelli, three regime designs |
| ***TIE*, *KV* & *DPP*/*CM*** | [early-works-and-method.md](./references/early-works-and-method.md) | `TIE §17/§30–31/§96–97`, `TIE`/`KV` dating debate, `KV` evolution, `DPP`+`CM` (`CM II.12`) attribution guardrail, Huygens (`Letter 32`) & Tschirnhaus (`Letters 81, 83`) |
| **88 Extant *Letters*** | [letters-and-corpus-map.md](./references/letters-and-corpus-map.md) | Gebhardt notation guide, cross-corpus map, essential letters (`12, 17, 19–27, 30, 32, 48, 50, 52–56, 58, 64, 68, 73, 76, 78, 80–83`) |
| **Calibration & Evals** | [dialogues-and-calibration.md](./references/dialogues-and-calibration.md), [evals/evals.json](./evals/evals.json), [docs/evaluation.md](./docs/evaluation.md) | 7 misreadings, 2 full exemplars, 19 externalized eval cases, scoring rubrics & A/B test records |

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
