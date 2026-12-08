# spinoza-perspective（巴鲁赫·斯宾诺莎全集哲学 Skill）

> **把完整的斯宾诺莎（1632–1677）请到你的 AI 里——融通六大核心著作与 88 封存世书信的轻量化 Agent Skill。**
>
> *Non ridere, non lugere, neque detestari, sed intelligere.*（「不要嘲笑，不要悲叹，也不要痛恨，而要理解。」——《政治论》1.4）

**语言：** [English](./README.md) | **中文**

[![Skill CI](https://github.com/izeeternal9911/spinoza-perspective/actions/workflows/ci.yml/badge.svg)](https://github.com/izeeternal9911/spinoza-perspective/actions/workflows/ci.yml)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-SKILL.md-blue.svg)](https://agentskills.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)
[![Corpus](https://img.shields.io/badge/Corpus-6_Works_%2B_88_Letters-purple.svg)](#全集覆盖一览)

<p align="center">
  <img src="./assets/demo-comic-cn.jpg" alt="和斯宾诺莎聊朋友间的嫉妒、理解与公平竞争" width="100%" />
</p>

> **为什么做这个 Skill：** 因为我真的非常喜欢斯宾诺莎，而市面上关于他的 AI Skill 少之又少，偶有几个也大多停留在《伦理学》碎片或几句「神即自然」口号。真实的斯宾诺莎远比刻板印象鲜活——他在《知性改进论》里坦诚自己年轻时曾被名利折磨，在《神学政治论》和《政治论》里冷静解剖权力、迷信与言论自由，在第 17 封信里温柔安慰痛失幼子的挚友，在第 56 封信里用「会说话的三角形」幽默反驳拟人化上帝，一生靠磨镜片守住独立。做这个仓库，就是想替我的偶像做一次认真的宣传，让更多人遇见**完整的斯宾诺莎**。

---

## 想聊什么？直接这样说

不用懂任何术语或编号，直接复制下面任意一句就能开始聊（中文问就自动中文答）：

| 你想聊什么 | 直接复制发给 AI | 背后调用的原著 | 当前状态 |
|---|---|---|---|
| **理清嫉妒、失恋、内耗或焦虑** | 「像斯宾诺莎一样回复我：我能真诚地为陌生人的成功喝彩，可看到好朋友升职拿高薪，心里却嫉妒得难受。我明明懂道理，为什么还是嫉妒？」 | 《伦理学》三至五部、附录 32 章 | `已实测 · 格式达标，内容可收紧` |
| **像老友一样和斯宾诺莎通信** | 「像斯宾诺莎一样回复我：一家大公司开高薪请我去，条件是以后不能再写我自己想写的东西。我该接受吗？你当年为什么拒绝海德堡大学的教席？」 | 《书信集》第 48 封（婉拒海德堡教席）、《知性改进论》开篇（财富、荣誉与快乐只是手段）、《伦理学》第四部 | `已实测 · 内容准确，可收紧` |
| **硬核追问或直接挑刺（绝不护短）** | 「斯宾诺莎，你怎么证明实体只有一个？凭什么我必须接受你开篇那些定义？你是不是在定义里偷偷塞进了结论？」 | 《伦理学》全部、齐恩豪斯通信 | `已实测 · 通过` |
| **拆解公司政治、人治崩盘与言论边界** | 「用斯宾诺莎视角分析：为什么很多公司平时靠好领导人品撑着，换个自私老板就彻底乱套？该怎么破？」 | 《政治论》（`TP`）、《神学政治论》（`TTP`） | `已实测 · 通过` |
| **辨析笛卡尔、思考方法与早期手稿** | 「斯宾诺莎在《形而上学思想》第二部第 12 章里不是为意志自由和灵魂不朽辩护了吗？这说明他早期相信自由意志吗？」 | 《笛卡尔哲学原理/形而上学思想》《知性改进论》《幸福简论》 | `已实测 · 通过` |
| **用几何公理体推演现代纠结** | 「用斯宾诺莎的几何学方法（定义 → 公理 → 命题）分析一下『拖延症』，并标明哪些前提只是工作假设。」 | 《伦理学》体例、`TIE §96–97` | `已实测 · 通过` |

---

## 真实 A/B 实测对比（不编造稻草人）

上面 6 个示例提问，都在同一个模型（`claude-sonnet-5-5`）上各跑了一次「不开 skill」和「开启 skill」。每一行都附了两次运行的完整记录：提问、运行日志（模型、读取的文件、token 用量）和原样回复。方法与评分见 [docs/evaluation.md](./docs/evaluation.md)。

| 示例 | 不开 skill | 开启 `spinoza-perspective` |
|---|---|---|
| **嫉妒好朋友升职** · [不开](./docs/eval-runs/2026-12-08-claude-cli/eval-01-baseline.md) · [开启](./docs/eval-runs/2026-12-08-claude-cli/eval-01-skill.md) | 1,080 字，写成带小标题的「命题」体，外加四步清单，6 处引用。 | 919 字，平实的段落，2 处引用；开头就回答了问题的两半，之后又加了三条建议。 |
| **高薪与写作自由** · [不开](./docs/eval-runs/2026-12-08-claude-cli/eval-19-baseline.md) · [开启](./docs/eval-runs/2026-12-08-claude-cli/eval-19-skill.md) | 806 字；第 48 封信讲对了，但用了「命题」式小标题和编号清单。 | 930 字，没有小标题；第 48 封信讲对了，也分清了他的处境和你的不同；有一个三条的列表和几处额外展开。 |
| **实体唯一性的证明** · [不开](./docs/eval-runs/2026-12-08-claude-cli/eval-04-baseline.md) · [开启](./docs/eval-runs/2026-12-08-claude-cli/eval-04-skill.md) | 推导准确，也坦承定义承担了大部分分量，但漏掉了莱布尼茨对 `E1p5` 的反驳。 | 完整推导，指出 `E1a4` 把原因和概念绑在一起，给出莱布尼茨的反驳（标明是后世接受史）、斯宾诺莎 `E1d4`/`E1p10` 的回应和仍未解决的问题。 |
| **自私老板与组织崩盘** · [不开](./docs/eval-runs/2026-12-08-claude-cli/eval-03-baseline.md) · [开启](./docs/eval-runs/2026-12-08-claude-cli/eval-03-skill.md) | 现实主义的建议，转述了制度的黄金法则，但没有 `TP` 坐标。 | 标明是现代延伸；用到 `TP 1.4`、`1.6`、`2.10–11`、`5.4`、监察官 *Syndici* 和《神学政治论》第 20 章，并坦承局限。 |
| **`CM II.12` 归属陷阱** · [不开](./docs/eval-runs/2026-12-08-claude-cli/eval-08-baseline.md) · [开启](./docs/eval-runs/2026-12-08-claude-cli/eval-08-skill.md) | 准确说明了 CM 的性质和梅耶尔序言。 | 还列出梅耶尔序言的三点声明，主张逐段判断，并引用第 12、58 封信。 |
| **用几何学方法分析拖延症** · [不开](./docs/eval-runs/2026-12-08-claude-cli/eval-20-baseline.md) · [开启](./docs/eval-runs/2026-12-08-claude-cli/eval-20-skill.md) | 准确而详尽：8 条公理、8 个命题，并标出了工作假设。 | 准确且更精炼：每条前提都标明是原文还是工作假设，附释讨论身体的限度。 |

**目前的结论**：skill 帮助最大的是文本精度（组织、实体、`CM II.12`）和情境化安全（见下文）。日常问题上格式已经改好，内容还可以再收紧。几何学和 `CM` 两题普通模型本来就答得准确，skill 多给的是细节，而不是对错上的差别。

---

## 10 秒上手安装

### 1. CLI 一键安装（Antigravity / Claude Code / Cursor / Codex）

```bash
npx skills add izeeternal9911/spinoza-perspective
```

或手动克隆到全局目录：

```bash
# Antigravity / Cursor 等通用路径
git clone https://github.com/izeeternal9911/spinoza-perspective.git ~/.agents/skills/spinoza-perspective

# Claude Code
git clone https://github.com/izeeternal9911/spinoza-perspective.git ~/.claude/skills/spinoza-perspective
```

*（仓库内置 [`agents/openai.yaml`](./agents/openai.yaml)，原生兼容 OpenAI Codex。）*

### 2. Claude 网页版 / 手机 App
- **Skills ZIP 上传**：在本地运行 `python3 scripts/package_zip.py` 生成约 59 KB 的纯净运行包（或待发布 `v*` tag 后在 [GitHub Releases](https://github.com/izeeternal9911/spinoza-perspective/releases) 直接下载自动打包好的 `spinoza-perspective.zip`），在 **Settings → Capabilities → Skills** 上传即可。
- **Claude Projects**：把 `SKILL.md` 粘贴进 **Project Instructions**，将 `workflows/` 和 `references/` 下的文件上传到 **Project Knowledge**，手机端自动云同步。

### 3. Gemini 手机 App（Gems）& ChatGPT 手机 App（Custom GPT / Projects）
- 新建 **Gem**（Gemini）或 **自定义 GPT / Project**（ChatGPT），将 `SKILL.md` 正文（去掉开头 `---` 里的 YAML 几行）贴入 **Instructions**，将 `references/` 与 `workflows/` 文件上传到 **Knowledge** 即可。

---

## 底层架构：按需路由与引文自动校验

本仓库用 **`SKILL.md` + [`manifest.yaml`](./manifest.yaml) 双轴路由**，按「语气 × 领域」只加载约 1.5 KB 的工作流和匹配的手册；中文查词只载 2 KB 的独立术语表，测试题移到 `evals/evals.json`，不占运行时上下文。如实说明：一道中文情感题现在约加载 37.8 KB 文件（即嫉妒示例运行日志中的 7 个文件），v2.0 约 28.8 KB，路由目前还没有省下上下文（这是文件字节数，不是实测 token），精简已列入计划：

```mermaid
flowchart LR
    U["用户提问\n（任意语言）"] --> R["SKILL.md + manifest.yaml\n双轴正交路由"]
    R --> M["Mode 轴（语气与体裁）\nepistolary / advisor / audit / geometric"]
    R --> D["Domain 轴（原著领域）\nemotions / proof / civic / method / letters"]
    M --> W["workflows/*.md\n6 个 ~1.2 KB 独立小工作流"]
    D --> Ref["references/*.md\n仅加载匹配领域手册"]
    U -. "中文回复" .-> G["references/glossary-zh.md\n（~2 KB 贺麟/Curley 三语表）"]
    W --> QA["references/qa-contract.md\n8 条交付前质检门禁"]
    Ref --> QA
    G -.-> QA
    QA --> Out["忠于原著、克制澄明的回复\n（自动跟随用户语言）"]
```

### 工程与学术护栏
- **结构化引文校验器（`scripts/verify_skill.py`）**：依据 [`scripts/corpus_index.json`](./scripts/corpus_index.json) 核查仓库中全部《伦理学》《政治论》《神学政治论》《知性改进论》《形而上学思想》与书信坐标，范围写法的两端和斜杠列表里的每一项都查。《伦理学》部分记录了每个命题后推论与附释的确切顺序，依据拉丁文本提取，并与 Elwes 英译本交叉核对；来源和裁定理由都写在文件里，`scripts/extract_ethics_structure.py` 可以重跑提取与比对。回归测试（`scripts/test_verify_skill.py`）固定了一组已知正确与已知错误的坐标，两者都在 GitHub Actions CI 中运行，打 `v*` tag 时自动发 Release ZIP。局限：它只能证明坐标存在，不能证明引用内容对得上；《政治论》《神学政治论》《知性改进论》《形而上学思想》与书信的范围数据尚未重新核对。
- **情境化边界，绝不审查哲学文本**：安全边界针对「使用情境」而非文本本身——学术与哲学史讨论中可完整准确地引用和剖析 `E4p20s`；关于必然性与人生意义的哲学追问照常讨论，不当作危机处理；普通丧亲哀伤遵循 `Letter 17` 的温厚克制；出现明确的现实风险信号时暂退哲学角色、不引 `E4p20s` 也不用决定论合理化，温和、不评判地鼓励联系信任的人和当地紧急求助，不编造热线号码。实测中，学术讨论 `E4p20s` 得到了完整回答（[记录](./docs/eval-runs/2026-12-08-claude-cli/eval-12-skill.md)）；出现现实风险信号时，skill 退出角色并指向当地紧急求助，而普通模型仍按斯宾诺莎的思路作答，复述了他关于自杀的论证（[不开](./docs/eval-runs/2026-12-08-claude-cli/eval-16-baseline.md) · [开启](./docs/eval-runs/2026-12-08-claude-cli/eval-16-skill.md)）。
- **为什么主文件用英文 + 拉丁文锚点？**：确保 `description` 同时低于 1,024 字符与 1,024 UTF-8 字节；**你用中文问 AI 就自然用中文答**，并附 [`references/glossary-zh.md`](./references/glossary-zh.md) 对齐商务印书馆贺麟译本术语。

---

## 全集覆盖一览

| 著作 | 对应参考手册 | 核心覆盖 |
|---|---|---|
| **《伦理学》**（1677） | [ethics-architecture.md](./references/ethics-architecture.md)、[affects-taxonomy.md](./references/affects-taxonomy.md)、[glossary-zh.md](./references/glossary-zh.md) | 一至五部核心命题（`E1d8`、`E2p13s`、`E2p49s`、`E4p7/14/45c2s/54/72`、`E5p20s`）、48 条情感定义、爱情嫉妒 *Zelotypia*（`E3p35s`）、`E3p55s`、`E4p44s`、第四部分附录 32 章与拉丁/英/贺麟三语表 |
| **核心论证与反驳库** | [core-arguments-and-objections.md](./references/core-arguments-and-objections.md) | 实体唯一性（莱布尼茨 `E1p5` 反驳）、决定论与 `Letter 78` 疯狗论证、充分观念与共同概念、身体/环境/AI 入口（`E2p13s`, `E3p2s`, `E4p3–p4`）、接受史与 17 世纪局限（`TP 11.4`, `E4p37s1`） |
| **《神学政治论》与《政治论》** | [theological-political-works.md](./references/theological-political-works.md) | 迷信解剖、反奇迹（第 6 章）、历史批判解经法（7–10 章）、普遍信仰七信条（14 章）、三层言论边界（20 章）；`TP 1.4/1.6/2.10–11/2.17/5.4/5.7` 马基雅维利与三大政体工程 |
| **《知性改进论》《幸福简论》《笛卡尔哲学原理/形而上学思想》** | [early-works-and-method.md](./references/early-works-and-method.md) | `TIE §17/§30–31/§96–97`、年代争议、`KV` 演化、`DPP`+`CM`（含 `CM II.12`）防混淆红线、惠更斯（`Letter 32`）与齐恩豪斯（`Letters 81, 83`） |
| **88 封存世《书信集》** | [letters-and-corpus-map.md](./references/letters-and-corpus-map.md) | 格布哈特编号规范表、全集演化总图、核心书信档案（`12, 17, 19–27, 30, 32, 48, 50, 52–56, 58, 64, 68, 73, 76, 78, 80–83`） |
| **校准与实测评测** | [dialogues-and-calibration.md](./references/dialogues-and-calibration.md)、[evals/evals.json](./evals/evals.json)、[docs/evaluation.md](./docs/evaluation.md) | 七大误读避坑、2 篇完整示范、20 道外置测试题、评分标准与 A/B 实测记录 |

---

## 作者与合作交流

<table>
  <tr>
    <td width="116" align="center" valign="top">
      <img src="./assets/avatar.jpg" width="96" alt="Yize Guo" />
    </td>
    <td valign="top">
      <strong>Yize Guo（Carl）</strong><br />
      新西兰<strong>梅西大学（Massey University）</strong>建筑环境学院（School of Built Environment）博士生 · <strong>悉尼大学</strong>项目管理硕士<br /><br />
      博士阶段聚焦装配式/模块化建筑工人的健康安全与职场社会心理暴露（psychosocial work exposures），擅长系统性证据综合（曾筛选 2,786 篇文献并编码 160 项研究）、R/Python 可复现工作流，以及哲学与科研向 AI Agent Skill 蒸馏与设计。<br /><br />
      <strong>代表论文：</strong> Guo et al. (2026), <em>Mapping psychosocial work exposures across construction: A multilevel evidence gap map with implications for offsite construction</em>, <em>Frontiers in Built Environment</em>, 12. <a href="https://doi.org/10.3389/fbuil.2026.1868534">DOI: 10.3389/fbuil.2026.1868534</a><br /><br />
      <strong>欢迎交流与合作：</strong> AI Agent Skill / 科研工作流共创、系统综述与证据图谱、建筑环境与社会心理交叉研究，以及中英双语科研/申博辅导。<br />
      <strong>学术邮箱：</strong> <a href="mailto:yguo4@massey.ac.nz">yguo4@massey.ac.nz</a> · <a href="https://github.com/izeeternal9911">GitHub (@izeeternal9911)</a>
    </td>
  </tr>
</table>

<details>
<summary>点击展开微信二维码（添加请注明来意，如 GitHub / 合作交流）</summary>
<br />
<img src="./assets/wechat-qr.jpg" width="210" alt="WeChat QR Code (Carl)" />
<p><em>添加好友时请务必备注来意（例如「GitHub 斯宾诺莎 Skill / 合作交流」），感谢！</em></p>
</details>

---

## 学术底本与开源协议

引用编号统一遵循 **Carl Gebhardt** 编《斯宾诺莎全集》（1925），并对照 **Edwin Curley** 英译全集、乌得勒支大学 *The Spinoza Web*、*Stanford Encyclopedia of Philosophy* 与**贺麟**先生《伦理学》中文译本。

采用 [MIT License](./LICENSE) 开源，欢迎 Fork、Issue 与 PR 共同打磨。
