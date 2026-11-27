---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261124
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=C9XzsJF-FNY"
original_title: "Anthropic 工程師：別再做 AI Agent 了！改用 Skills 的 6 個層級｜Jay E"
channel: "Andy Lin 林玉堂"
video_id: "C9XzsJF-FNY"
duration: "未知長度"
domain: "AI工程"
---

# Anthropic 工程師：別再做 AI Agent 了！改用 Skills 的 6 個層級｜Jay E (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/C9XzsJF-FNY/maxresdefault.jpg)

原始來源與影片：[Anthropic 工程師：別再做 AI Agent 了！改用 Skills 的 6 個層級｜Jay E](https://www.youtube.com/watch?v=C9XzsJF-FNY) | 創作者：Andy Lin 林玉堂

---

## SOURCE | 資訊源評估
* **準確性**: 中高 - 核心論點準確轉譯 Barry Zhang 與 Boris Cherny 公開演講及訪談（源自 Jay E）；惟逐字稿受 ASR 迴圈干擾，遺失 L1、L4、L5 原話。
* **易理解性**: 中 - 「晶片／OS／軟體」類比清楚；標題屬流量修辭，實質反對「為每任務造獨立 Agent」。
* **觀看策略建議**: 略過 `[02:07-03:40]` 受損段，精讀 `[01:05]` 類比、`[04:30]` L2、`[05:27]` L3 及 `[06:28]` L6 剪枝反思。

## NAPKIN | 餐巾紙
* **一句話**：停止堆砌百個脆弱的專用 Agent，改採「單一通用 Agent ＋ 開放標準 Skills ＋ 依模型升級定期裁剪舊規則」。
* **餐巾紙公式**：
$$\mathcal{E}_{\text{sys}} = \frac{\mathcal{I}_{\text{model}} \cdot \sum_{i=1}^{k} \mathcal{S}_i(\text{on-demand})}{1 + \mathcal{O}_{\text{agents}} + \mathcal{H}_{\text{legacy}}}$$
> **公式白話解析**：系統有效產出 $\mathcal{E}$ 由模型智商 $\mathcal{I}$ 與按需載入的技能 $\mathcal{S}_i$ 決定；分母中多 Agent 編排稅 $\mathcal{O}$ 與舊模型補丁束縛 $\mathcal{H}$ 越高，能力折損越嚴重。
* **行動觸發**：依「Do it once, then skillify it」將重複工作流封裝為 `.claude/skills/<name>/SKILL.md`，每半年執行一次規則歸零消融測試。

### 餐巾紙草圖
```text
┌─────────────────────────────────────
│ [模型 CPU] Frontier LLM (通用推理核心)
│     ▲
│ [核心 OS]  單一通用 Agent (Claude Code / Cowork)
│     ├── L1 Metadata (~100 tokens 常駐索引)
│     ├── L2 Instruction (SKILL.md 按需讀取)
│     └── L3 Resource (scripts/ references/ 沙盒執行)
│ [演化]    模型升級 ──▶ 消融測試 ──▶ 刪除 80% 舊規則
└─────────────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 團隊打造上百個專用 AI Agent 戰隊，為何維護成本極高卻難在業務落地？
* **核心答案**: 以單一通用 Agent 為 OS，將程序知識封裝為漸進揭露的標準 Skills，並隨模型進化定期剪枝舊規則。
* **論證結構**: 破除 Agent 數量迷思 ➔ 硬體/OS/應用類比 ➔ 三層架構與開放標準 ➔ Skill 實戰層級（L2/L3） ➔ 頂尖反轉（L6 去規則化）。

### 章節/時間軸骨架
1. **[00:00] 破題與類比**: 批評追求百個 Agent；提出「模型＝晶片、Agent＝OS、Skill＝軟體」。
2. **[01:15] Barry Zhang 提醒**: 通用底層已夠強，缺的不是更多「負責人」，而是領域工作技能。
3. **[02:02] 三層與開放標準**: （含 ASR 雜訊）說明「模型＋提示詞＋外部 Skills」三層架構，跨平台標準不受廠商綁架。
4. **[04:23] Level 2 Skillify**: 「Do it once, then skillify it」，實作一次後打包為技能。
5. **[05:27] Level 3 螢幕錄製**: 針對網頁後台等非文字流程，以螢幕錄影生成技能（`[06:09-06:18]` ASR 迴圈跳過 L4–L5）。
6. **[06:28] Level 6 反轉忠告**: Boris Cherny 指出舊規則成緊箍咒，刪除 80% 指令反而釋放模型能力。
7. **[07:56] 總結**: 從 Agent 數量轉向技能深度與定期修剪；引導至原版 16 分鐘影片。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌─────────────────────────────────────
│ 前提 1: 通用模型能力已超越多數硬編碼工作流
│ 前提 2: 一任務一 Agent 導致上下文割裂與高維護稅
│ 前提 3: 舊規則堆疊會限制新世代模型推理空間
│    ▼
│ 推論: 將領域知識抽離為按需載入的標準 Skills
│    ▼
│ 結論: 單一強核 OS ＋ 模組化 Skills ＋ 定期剪枝
└─────────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[01:05] 堆疊類比**: Barry Zhang 以「無須買 100 台電腦，只需裝軟體」破除多 Agent 崇拜。
2. **[04:35] L2 原則**: 原音引述 *"do it once, then skillify it"*，以實戰會話沉澱取代空想撰寫。
3. **[05:27] L3 螢幕錄製**: 瀏覽器點擊操作透過螢幕錄製與旁白示範，自動編譯為可執行技能。
4. **[06:28] 消融實證**: Boris Cherny 揭示舊規則成緊箍咒，引述刪除 **80%** 系統指令之實證。

### ASR 聽力同音字/專業術語校正表
* **[00:00] `AIAgin` / `Agin`** ➔ **`AI Agent`**（通用人工智慧代理人）。
* **[00:12] `Nthropic` / `Anthropy`** ➔ **`Anthropic`**（Claude 系列開發商）。
* **[01:05] `電腦經兵` / `主義系統`** ➔ **`電腦晶片（CPU）` / `作業系統（OS）`**。
* **[01:15] `Berry Zhang`** ➔ **`Barry Zhang`**（Anthropic 工程師）。
* **[03:40] `魔星` / `哈尼系統提示時` / `三成架構`** ➔ **`模型` / `系統提示詞` / `三層架構（Progressive Disclosure）`**。
* **[04:30] `Skillsify`** ➔ **`Skillify`**（Claude Code `/skillify` 工作流）。
* **[05:27] `雷伯三` / `打開會函氣`** ➔ **`Level 3` / `打開瀏覽器`**（Cowork Record a Skill）。
* **[06:28] `LAMO6` / `Tactical Lead`** ➔ **`Level 6` / `Technical Lead Boris Cherny`**（Claude Code 負責人）。
* **[07:25] `創害相應` / `Define that more on the model`** ➔ **`Product Overhang / Unhobbling`**（模型能力超前腳手架）。

### 事實主張提取與全聯網查證對照矩陣

* **[01:05] 主張 1：Barry Zhang 主張以「模型＝晶片、Agent＝OS、Skill＝軟體」取代多 Agent 堆砌。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Barry Zhang 與 Mahesh Murag 於 Anthropic 演講明確提出此類比，主張由通用 Agent 動態載入程序性知識資料夾。
  - **佐證來源**：[Anthropic Engineering - Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

* **[03:42] 主張 2：Skills 採三層漸進揭露且為跨平台開放標準，不受單一廠商綁架。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：`agentskills.io` 定義 Metadata、Instructions 與 Resources 三層載入；Anthropic 已將標準捐贈予 Linux 基金會 AAIF，獲多平台採用。
  - **佐證來源**：[Agent Skills Specification](https://agentskills.io/specification) / [Anthropic - Donating Agent Skills to AAIF](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)

* **[04:30] 主張 3：L2 為 Skillify、L3 為螢幕錄製生成技能；全片涵蓋「6 個層級」。**
  - **查核評級**：【⚠️ 部分不符 / 缺乏脈絡】
  - **查核事實說明**：`/skillify` 與 Claude Cowork `Record a Skill` 均屬實；但本片逐字稿因 ASR 迴圈遺漏 L1、L4、L5，僅存 L2、L3 與 L6。
  - **佐證來源**：[Anthropic Engineering - Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)

* **[06:28] 主張 4：Boris Cherny 因模型升級刪除 80% 提示詞指令，建議定期清理舊規則。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Boris Cherny 於 YC 訪談證實 Opus 5 後團隊經消融研究移除逾 80% Claude Code 系統提示詞且無損效能，並提出 Product Overhang 與 Unhobbling。
  - **佐證來源**：[Y Combinator - Boris Cherny: We Cut 80% of Claude Code's Prompt](https://www.youtube.com/watch?v=qyPCVqFUyDo)

### 隱形假設與邊界條件
* **隱形假設**: 使用具備強大長程規劃與工具呼叫能力的前沿模型，且執行環境具沙盒隔離能安全運行 `scripts/`。
* **邊界條件 (失效場景)**:
  * **高合規確定性流程**：金融清算或醫療稽核須保留確定性狀態機檢核，不可自由發揮。
  * **大規模技能衝突**：累積數百個 `SKILL.md` 時，僅靠 `description` 語意匹配易發生觸發衝突。
  * **小參數量本地模型**：能力不足時刪除 80% 提示詞將導致崩潰，仍需結構化護欄。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 「別再做 AI Agent」屬吸睛修辭，實為反對過度切分專用 Agent；且忽略多 Skills 共用單一上下文時的越權與提示詞注入風險。
* **知識連接**: 呼應 Unix 哲學「單一核心＋可組合工具」及《The Bitter Lesson》——彌補舊模型缺陷的人工規則終將被更強模型淘汰。
* **行動觸發**: 建立版本控管的 `.claude/skills/` 目錄，排定每季「Prompt Ablation Day」執行歸零重測。

### 留白提問 (Guided Reflection)
* **提問 1**：收斂為「單一 Agent ＋ 百個 Skills」後，敏感資料權限如何隔離？
  * **架構師視角 (引導思路)**：不可依賴 `SKILL.md` 文字防線。須將權限下沉至 Runtime 層，依當前 Skill 動態簽發最小權限 Token，並將高風險腳本隔離於獨立沙盒或 MCP 閘道器後端。
* **提問 2**：在「保留領域知識」與「避免束縛模型（Unhobbling）」間如何劃界？
  * **架構師視角 (引導思路)**：區分 **「教怎麼想（How）」** 與 **「定義何為正確（What invariants）」**。繁瑣步驟隨模型升級刪除；專有 Schema 與驗證不變量則永久留存。

### 跨域映射
* 在 **作業系統設計**，這叫 **動態連結庫（DLL）與按需分頁（Demand Paging）**，呼叫時才載入模組。
* 在 **組織管理**，這叫 **通才核心幕僚 ＋ SOP 手冊庫**，而非為每個專案聘用互不連通的專職主管。

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[01:05] 運算架構三層類比**
   * *「電腦晶片是 AI 模型，作業系統是 Agent，軟體應用才是 Skill。你不是要買 100 台電腦，裝好軟體就夠了。」*
   * **推薦理由**: 全片最精煉架構定錨，清楚劃分 Model、Agent 與 Skill 邊界。
2. **[06:28] Boris Cherny 減法思維**
   * *「過去寫的規則成了緊箍咒……模型升級後，高達 80% 的指令其實都在限制模型發揮。」*
   * **推薦理由**: 顛覆堆砌提示詞慣性，點出 AI 系統須隨底層智商持續剪枝。

## STRUCTURE MAP | 全片架構結構圖
```text
┌────────────────────────────────────
│ [痛點] 百個專用 Agent ──▶ 維護稅爆炸
│    ▼
│ [範式] 單一通用 OS ＋ 開放標準 Skills
│    ├── 架構: Metadata ➔ SKILL.md ➔ Scripts
│    ├── 生產: L2 /skillify ／ L3 螢幕錄製
│    └── 演化: L6 Boris Cherny 剪枝 80% 舊規則
└────────────────────────────────────
```

---

# Anthropic 工程師：別再做 AI Agent 了！改用 Skills 的 6 個層級｜Jay E (Architectural Deep Dive)

## 前言/背景
「一任務一 Agent」導致上下文孤島與編排維護稅。隨前沿模型推理躍進，業界轉向 **Agent Skills 開放標準** 與定期 **Unhobbling** 剪枝架構。

## 章節詳細技術拆解

### 1. Agent Skills 三層漸進揭露與跨平台架構
`agentskills.io` 採三階段延遲載入解決 Context 膨脹：
1. **Discovery（常駐，~100 tokens/skill）**：僅讀 YAML Frontmatter `name` 與 `description` 作索引。
2. **Activation（按需，< 5,000 tokens）**：語意命中後才讀入完整 `SKILL.md`。
3. **Execution（零預設消耗）**：按需讀取 `references/` 或沙盒執行 `scripts/`，僅回傳 `stdout`。

```yaml
# ~/.claude/skills/release-changelog/SKILL.md
---
name: release-changelog
description: Analyze git commits since last tag and draft release notes.
---
```

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：單一 Agent 可掛載數百技能不爆 Context；符合 AAIF 標準可跨工具複用。
* **劣勢與成本 (Cons & Overheads)**：依賴 `description` 觸發精準度；動態讀檔增 1–2 次工具延遲。
* **選型建議**：適合工具鏈與 SOP 自動化；高頻毫秒級單一 API 管線仍採傳統後端程式。

### 2. 經驗捕捉與減法工程：Skillify、螢幕錄製與 Unhobbling
* **實戰捕捉（L2 `/skillify` 與 L3 Record a Skill）**：先陪 AI 完成一次（Do it once）再 `/skillify` 匯出 `SKILL.md`；GUI 流程則以螢幕錄影＋旁白編譯步驟。
* **對抗 Product Overhang（L6 消融剪枝）**：舊模型時期 `CLAUDE.md` 與補丁常成新模型絆腳索。大改版時應清空規則重測裸模型，僅對實際失敗點補回最小約束。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：降封裝門檻，隨模型迭代線性釋放能力。
* **劣勢與成本 (Cons & Overheads)**：剪枝需搭 Eval Suite，否則易行為飄移。
* **選型建議**：僅對「推理指導類」規則消融；資安不變量留存於確定性程式。

## 總結與結論
* **核心技術洞察 1（單核優於戰隊）**：以「單一通用 Agent ＋ `SKILL.md` 技能庫」取代重複造獨立 Agent。
* **核心技術洞察 2（現場捕捉技能）**：透過 `Do it once, then skillify it` 與螢幕錄製沉澱隱性知識，勝過空想提示詞。
* **核心技術洞察 3（規則具生命週期）**：警惕 Product Overhang，定期消融剪枝 80% 過時指令以釋放模型潛力。

**Source URL:** https://www.youtube.com/watch?v=C9XzsJF-FNY
