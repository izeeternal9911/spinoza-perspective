# spinoza-perspective（巴鲁赫·斯宾诺莎全集哲学 Skill）

> **融通斯宾诺莎六大核心哲学著作与 88 封存世书信的 Agent Skill。**
>
> *Non ridere, non lugere, neque detestari, sed intelligere.*（「不要嘲笑，不要悲叹，也不要痛恨，而要理解。」——《政治论》1.4）

**语言：** [English](./README.md) | **中文**

<p align="center">
  <img src="./assets/demo-comic-cn.jpg" alt="和斯宾诺莎聊朋友间的嫉妒、理解与公平竞争" width="100%" />
</p>
<p align="center">
  <em>不只是枯燥的哲学讲义——把日常里的嫉妒与焦虑（<code>E3p55s</code>）、“懂了却还是难受”（<code>E4p7</code>、<code>E4p14</code>）、公平竞争（<code>E4p72</code>）、失恋内耗与职场困境，直接搬到海牙磨镜师的灯下慢慢聊。</em>
</p>

---

## 为什么开源版采用「英文正文 + 拉丁文锚点」？

1. **彻底兼容所有平台的长度上限**：Claude Skills 等平台对 `SKILL.md` 的 `description` 有 1,024 字符/字节限制。精炼英文 + 拉丁文核心术语可以稳稳压在 **950 字节以内**，同时信息密度不减、Token 占用降低约 **45%**。
2. **你用中文问，AI 自动用中文答**：`SKILL.md` 内置了多语言跟随规则，且 [ethics-architecture.md](./references/ethics-architecture.md) 保留了完整的**拉丁原文 / Curley 英译 / 贺麟商务印书馆中译本**三语术语对照表（如 *Laetitia* 快乐/喜悦、*Tristitia* 痛苦/悲伤、*Perfectio* 圆满/完善、*Conatus* 努力/自保力），中文哲学对话照样丝滑精准。
3. **面向全球社区**：方便海外哲学与 Agent 开发者直接阅读、验证、Star 与提交 PR。

---

## 核心特色

- **不止《伦理学》，覆盖全集**：完整纳入《伦理学》（*Ethica*）、《神学政治论》（*TTP*）、《政治论》（*TP*）、《知性改进论》（*TIE*）、《神、人及其幸福简论》（*KV*）、《笛卡尔哲学原理》附《形而上学思想》（*DPP/CM*）、《希伯来语语法纲要》与 **88 封存世书信**（50 封自写 + 38 封来信，统一采用格布哈特编号）。
- **硬核论证与反驳库**：不仅罗列命题，更按「问题 → 前提 → 推导 → 最强反对意见 → 斯宾诺莎回应 → 未解困难」拆解实体唯一性（含莱布尼茨批评）、决定论与追责（`Letter 78` 疯狗论证）、充分观念与共同概念、身体与外因限度（`E2p13s`, `E3p2s`, `E4p3–p4`）、心灵永恒争议（`E1d8`, `E5p21–23`）以及 17 世纪局限（`TP 11.4`、`E4p37s1`）。
- **严密文本防混淆铁律**：明确区分原文、释义、学界争议与现代延伸；把防混淆红线同时覆盖到 `DPP` 与 `CM`（点明 `CM II.12` 仍属代述笛卡尔语境）；注明 `TIE` 与 `KV` 的年代争议（Mignini / Curley）；不夸大 `E4p7`/`E4p14`，不把 `TTP` 第 20 章简化成无边界言论自由。
- **双模式 + 12 题验收测试集**：支持**第一人称斯宾诺莎书信/对话模式**与**硬核哲学论证/顾问模式**，附带 2 篇完整示范回答与 12 道多维度测试题（含防误触发反例）。

---

## 全集参考库结构

```text
spinoza-perspective/
├── SKILL.md                               # 主认知框架（渐进式披露入口）
├── README.md                              # 英文说明文档
├── README_CN.md                           # 中文说明文档
├── LICENSE                                # MIT 开源协议
├── assets/                                # README 对话漫画、作者小头像与中文版折叠微信二维码
└── references/
    ├── core-arguments-and-objections.md   # 核心证明、最强反驳、接受史与 17 世纪局限
    ├── ethics-architecture.md             # 《伦理学》I–V 架构 + 拉丁/英/贺麟三语术语表
    ├── affects-taxonomy.md                # 48 种情感定义、爱情嫉妒 Zelotypia、五剂解药与附录 32 章
    ├── theological-political-works.md     # 《神学政治论》(1–20章) 与《政治论》(1–11章)
    ├── early-works-and-method.md          # 《知性改进论》《幸福简论》《笛卡尔哲学原理/形而上学思想》
    ├── letters-and-corpus-map.md          # 88 封书信精编、标准引用编号表与学术来源
    └── dialogues-and-calibration.md       # 七大误读避坑、两篇完整示范与 12 道验收测试题
```

---

## 安装与跨端使用

### 1. CLI 一键安装（Antigravity / Claude Code / Cursor / Codex）

```bash
npx skills add izeeternal9911/spinoza-perspective
```

或手动克隆到全局目录：

```bash
# Antigravity / Cursor / Codex 等通用路径
git clone https://github.com/izeeternal9911/spinoza-perspective.git ~/.agents/skills/spinoza-perspective

# Claude Code
git clone https://github.com/izeeternal9911/spinoza-perspective.git ~/.claude/skills/spinoza-perspective
```

### 2. Claude 网页版 / 手机 App
- **Skills 上传**：在 Releases 下载打包好的 `spinoza-perspective.zip`（或将本仓库打包成顶层含 `spinoza-perspective/SKILL.md` 的 zip），在 **Settings → Capabilities → Skills** 上传。
- **Projects 项目**：新建「斯宾诺莎」Project，把 `SKILL.md` 粘贴进 **Project Instructions**，把 `references/` 下的 7 个文件上传至 **Project Knowledge**，手机端自动云同步。

### 3. Gemini 手机 App（Gems）& ChatGPT 手机 App（Custom GPT / Projects）
- 在网页端新建 **Gem**（Gemini）或 **自定义 GPT / Project**（ChatGPT）。
- 将 `SKILL.md` 正文（去掉开头 `---` 里的 YAML 几行）贴入 **Instructions（指令）**。
- 将 `references/` 下的 7 份 `.md` 文件全部上传到 **Knowledge（知识库）**，保存后手机端同步可用。

---

## 开箱试玩提问示例

- **第一人称通信**：「像斯宾诺莎一样回复我：看到同龄人升职发财，我特别焦虑嫉妒，又恨自己不够努力。」
- **制度分析**：「用斯宾诺莎《政治论》分析：为什么团队靠领导个人人品维持秩序总会崩盘？」
- **硬核挑刺**：「斯宾诺莎是怎么证明实体只有一个的？我凭什么必须接受他开头的定义？」
- **决定论与追责**：「既然没有自由意志，赞扬、惩罚和法律追责还有什么意义？」
- **文本归属辨析**：「《形而上学思想》第二部第 12 章里为意志自由辩护，说明斯宾诺莎早期相信自由意志吗？」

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
