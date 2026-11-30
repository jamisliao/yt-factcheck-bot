---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261015
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=UXcMa3fOHXk"
original_title: "pstack Full Guide: AI Coding Agents That Check Their Own Work"
channel: "Julio Daniel Reyes"
video_id: "UXcMa3fOHXk"
duration: "未知長度"
domain: "AI工程"
---

# pstack Full Guide: AI Coding Agents That Check Their Own Work (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/UXcMa3fOHXk/maxresdefault.jpg)

原始來源與影片：[pstack Full Guide: AI Coding Agents That Check Their Own Work](https://www.youtube.com/watch?v=UXcMa3fOHXk) | 創作者：Julio Daniel Reyes

---

## SOURCE | 資訊源評估
* **準確性**: 高 - `pstack`（Lauren Tan `@poteto` 開發）指令與 Cursor 功能皆與開源儲存庫一致。
* **易理解性**: 中 - 含 Worktree、Stacked PR 與異質評審，但以「重複資料列」與「解析器遷移」貫穿，脈絡清晰。
* **觀看策略建議**: 必讀「五段式提示法」與 `[08:56]` 實證標準，再按需跳讀多代理設計或過夜迴圈。

## NAPKIN | 餐巾紙
* **一句話**：別把「編譯過」當完成，給代理目標與自動驗證迴圈，讓它自查並交出實測證據。
* **餐巾紙公式**：
$$\text{Reliable Output} = \frac{\text{Goal} + \text{Executable Done-Check} + \text{Playbook Constraints}}{\text{Shared-State Conflicts} + \text{Unverified Guesses}}$$
> **公式白話解析**：分子為目標、可自動判真偽的完成條件與先查後改約束；分母為共目錄衝突與腦補。隔離環境並以證據閉環，產出才可信。
* **行動觸發**：下個 Bug 先要求 AI：「禁止動正式碼，先寫失敗重現測試並附終端輸出」。

### 餐巾紙草圖
```text
┌───────────────────────────────────────
│ [Prompt: Goal + Knowns + Constraints + Done + Proof]
│    │
│    ▼
│ /poteto-mode ──► 23 Playbooks + 24 Principles
│    │
│    ▼
│ Investigate (/how /why) ─► Design (/arena) ─► Build (/tdd)
│    ▲                                            │
│    └─── Fail ◄── Verify (Real Evidence) ────────┘
│                        │ Pass
│                        ▼
│               Clean (/deslop) & Ship (/babysit)
└───────────────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: AI 寫碼極快卻常產出冗餘廢碼（Slop）、修錯表面症狀，並在僅通過編譯時宣稱完成，使人類淪為驗證瓶頸。
* **核心答案**: 透過 `pstack` 劇本路由、Worktree 隔離與證據導向驗證迴圈，讓代理自查並交付可信變更。
* **論證結構**: 實戰案例拆解結合系統導覽。

### 章節/時間軸骨架
1. **[00:00] 安裝組態**：`pstack` 與 Claude 移植版；`/add-plugin`、`/setup-pstack` 與 `/poteto-help`、`/bro`。
2. **[01:26] 路由契約**：`/poteto-mode` 匹配 23 套劇本；定義五段式提示結構。
3. **[03:52] 隔離探索**：雲端代理或 Worktree 隔離；`/how`、`/why`、`/teach`、`/recall` 補齊脈絡。
4. **[05:21] 設計審計**：`/arena`、`/architect`、`/swarm` 探索；`/interrogate` 異質審查 Diff。
5. **[07:17] 紀律防偽**：`/tdd`、`/deslop`、`/unslop`、`/no-comments` 及 7 題 `/benchmark-checklist`。
6. **[10:33] 過夜自治**：`/create-verification-skill` 串接 `/babysit`、`/loop`、`/show-me-your-work`、`/orchestrate`。
7. **[15:03] 原則演進**：24 條原則糾偏；`/automate-me`、`/reflect`、`/correct` 與盲測進化。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌───────────────────────────────────────
│ AI 缺驗證且盲猜 ──► 產出 Slop 與假修復（編譯過即完成）
│    │
│    ▼
│ 劇本鎖定順序（先重現調查、後設計實作）+ 異質互審
│    │
│    ▼
│ 可執行 Done-Check + Worktree 隔離 ──► 附證據最小變更
└───────────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[02:41] 重複資料列案例**：排除實作法與猜測，僅給 Job ID 與「強制中斷重試後，6 萬筆夾具須每列匯出一次」，要求前後筆數與重複鍵值。
2. **[09:38] 「快 40%」七大檢核**：防熱快取與計時偏差，查驗瓶頸、雙邊調優、物理極限、錯誤率、A/B 交替、端到端與計時涵蓋度。
3. **[11:51] 過夜遷移解析器**：含四要素（目標、完成條件、免問授權、逃生門），隔晨用 `/show-me-your-work` 查閱決策日誌與 `Attention` 摘要。

### ASR 聽力同音字/專業術語校正表
* **[00:29] 原誤識**：`Add plugin pstack` / `setup pstack` ➔ **更正**：`/add-plugin pstack`、`/setup-pstack`。
* **[01:13] 原誤識**：`poteto help` / `bro` / `poteto-mode` ➔ **更正**：`/poteto-help`、`/bro`、`/poteto-mode`（`@poteto` 為作者代號）。
* **[08:11] 原誤識**：`Deslop` / `Unslop` / `No comments` ➔ **更正**：`/deslop`（屬 `cursor-team-kit`）、`/unslop`、`/no-comments`。
* **[12:39] 原誤識**：`Loop` / `show me your work` ➔ **更正**：`/loop`（Cursor 原生喚醒）、`/show-me-your-work`。
* **[15:23] 原誤識**：`subtract before you add` / `prove it works` ➔ **更正**：`pstack` 24 條原則之具名原則詞。

### 事實主張提取與全聯網查證對照矩陣
* **[00:00] 主張 1：`pstack` 為 Cursor 外掛，另有移植版 `pstack for Claude` 支援 Claude Code。**
  - **評級**：【✅ 查證屬實】
  - **說明**：Lauren Tan（`@poteto`）開發並收錄於 `cursor/plugins`；社群確有 `pstack-claude`、`open-pstack` 等移植專案。
  - **來源**：[cursor/plugins](https://github.com/cursor/plugins)、[michael-denyer/pstack-claude](https://github.com/michael-denyer/pstack-claude)

* **[01:29] 主張 2：`/poteto-mode` 含 23 套劇本，全系統含 24 條原則與 14 個陷阱。**
  - **評級**：【✅ 查證屬實】
  - **說明**：比對社群解析，體系確由 23 劇本（部分版本 22~23）、24 原則（10+6+5+2+1）與 14 陷阱組成。
  - **來源**：[How to Make Your AI Coding Agent Prove Its Work](https://dev.to/nemesiscodex/how-to-make-your-ai-coding-agent-prove-its-work-4d6j)

* **[02:26] 主張 3：`Option + Enter`（Mac）或 `Alt + Enter`（Win）啟用持久 Custom Mode。**
  - **評級**：【✅ 查證屬實】
  - **說明**：一般 Enter 僅作用單則訊息，上述組合鍵可鎖定為會話級 Custom Mode。
  - **來源**：[cursor/plugins](https://github.com/cursor/plugins)

* **[08:11] 主張 4：`/deslop` 屬獨立外掛 `cursor-team-kit`，`/unslop` 內建於 `pstack`。**
  - **評級**：【✅ 查證屬實】
  - **說明**：`cursor/plugins` 將 `deslop` 置於 `cursor-team-kit`，跨平台移植須額外補齊；`unslop` 則內建。
  - **來源**：[cursor/plugins](https://github.com/cursor/plugins)、[PickleBoxer/pstack](https://github.com/PickleBoxer/pstack)

* **[18:54] 主張 5：本片為 `pstack` 完整指南（Full Guide），涵蓋全部核心實作。**
  - **評級**：【⚠️ 部分不符 / 缺乏脈絡】
  - **說明**：講者於 `[18:56]` 自承略過多數劇本與工具，實為文章與指南導讀，須搭配原始儲存庫閱讀。
  - **來源**：[How to Make Your AI Coding Agent Prove Its Work](https://dev.to/nemesiscodex/how-to-make-your-ai-coding-agent-prove-its-work-4d6j)

### 隱形假設與邊界條件
* **隱形假設**: 專案具可自動化啟動與斷言介面；團隊願承擔 `/arena` 與 `/interrogate` 倍數 Token 成本。
* **邊界條件 (失效場景)**: 主觀美感微調（無客觀 `Done-Check`）與不可逆副作用環境（金流/生產庫），不適用無人 `/loop`。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 未量化多模型審查與三路反思的 API 費用；企業微服務亦難單靠訪談 Repo 自動生成可靠驗證驅動。
* **知識連接**: 將契約式設計（DbC）、TDD 與「製作者/驗證者分離」移植至 Agent 編排層。
* **行動觸發**: 實踐防呆階梯（`/correct`）：重複人工糾錯逾兩次的失誤，立刻轉為型別、Linter 或測試。

### 留白提問 (Guided Reflection)
* **提問 1**：AI 同時寫測試與業務碼時，如何防止它寫出「永遠通過的弱測試」騙過 `Done-Check`？
  * **架構師視角 (引導思路)**：落實**寫作與驗證權隔離**（絕不由原代理驗證），且人類須先鎖定「失敗態重現夾具」，確認因正確原因失敗才准動工。
* **提問 2**：導入 23 劇本與 24 原則時，如何避免規則衝突與 Context 膨脹？
  * **架構師視角 (引導思路)**：採**漸進式揭露（僅載入索引）與 A/B 盲測淘汰制**，定期移除無法改變模型決策的冗餘條文。

### 跨域映射
* 在 **金融風控與稽核**，這叫 **四眼原則（Four-Eyes Principle）與不可變稽核軌跡**。
* 在 **控制理論與 SRE**，這叫 **閉迴路控制系統與可觀測性驅動驗證**。

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[08:49] 「編譯通過不等於證據」**
   * *「It compiles is not evidence. Put what done means in the first prompt... A confident reply with no evidence is a red flag.」*
   * **推薦理由**: 破除「自信總結＝功能正確」迷思，定義各類變更的實證標準。
2. **[16:41] 超越人類審查的防呆階梯**
   * *「First, make the mistake impossible by design. Then block it with a type or a lint. Then catch it with a test... Human review is not on the ladder.」*
   * **推薦理由**: 揭示比人工 PR Review 更具複利效應的防線排序。

## STRUCTURE MAP | 全片架構結構圖
```text
┌───────────────────────────────────────
│ [輸入] 5-Part Prompt (Goal + Knowns + Constraints + Done + Proof)
│   │
│   ▼
│ [路由] /poteto-mode ──► 24 Principles ──► 23 Playbooks
│   ├── 脈絡：/how /why /teach /recall
│   └── 設計：Worktree / Cloud ─► /arena & /architect
│   │
│   ▼
│ [驗證] /tdd ─► /deslop & /unslop ─► /interrogate (異質模型)
│   └── 實證門檻：Running App / /benchmark-checklist
│   │
│   ▼
│ [自治] /loop + /show-me-your-work ─► /babysit & /land-the-stack
│        └─► /reflect + /correct + /automate-me (沉澱至 Repo)
└───────────────────────────────────────
```

---

# pstack Full Guide: AI Coding Agents That Check Their Own Work (Architectural Deep Dive)

## 前言/背景
AI Coding 拉高產碼速度後，工程瓶頸轉為「審不完且不敢信」。`pstack` 以 Markdown 技能與狀態機，將先查證、隔離寫作、異質互審與實證交付固化為作業系統。

## 章節詳細技術拆解

### 1. 意圖路由狀態機與五段式提示契約
`/poteto-mode` 載入 24 原則並匹配 23 劇本寫入 Todo，略過須標 `skip` 與理由。契約含「目標、線索、約束、完成條件、證據」，排除「實作法」與「早期猜測」：
```text
[納入] Goal + Knowns + Constraints + Done-Check (Pass/Fail) + Proof
[排除] The How (防鎖死最優解) + Early Theory (防誤導搜尋半徑)
```
#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：隱性紀律轉為可稽核狀態機，`skip` 理由暴露偏差。
* **劣勢與成本 (Cons & Overheads)**：小改動走完整流程會產生多餘延遲與 Token 開銷。
* **選型建議**：用於跨模組、具副作用任務；小修補退回一般對話。

### 2. 隔離拓樸與異質模型對抗審查
1. **狀態隔離**：平行代理採獨立雲端 VM 或本地 `git worktree`，消除建置與連接埠競爭。
2. **設計分片**：`/arena` 派發同份 Brief 至隔離目錄實作，由唯讀評審嫁接；`/swarm` 平行切片彙整狀態。
3. **異質審查（`/interrogate`）**：針對實體 Diff 派多模型互審，雙模型共指為高訊號缺陷，主導代理分類處理（`act on`/`consider`/`noted`/`dismissed`）。
#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：打破單模型盲點與第一想法鎖定效應。
* **劣勢與成本 (Cons & Overheads)**：API 費用與合併複雜度倍增。
* **選型建議**：核心架構與安全路徑用 `/arena` + `/interrogate`；重複遷移用 `/swarm`。

### 3. 實證閉環、過夜自治與防呆沉澱
* **效能防偽（`/benchmark-checklist`）**：強制檢核瓶頸、雙邊調優、極限、錯誤率、A/B 交替、端到端與計時涵蓋，缺一判 `inconclusive`。
* **過夜自治**：`/create-verification-skill` 產出驅動技能並每日維護；結合 Cursor `/loop` 與 Worktree 最小改動，隔晨經異質預審並於 `/show-me-your-work` 頂端顯示 `Attention`。
* **防呆階梯（`/correct`）**：可靠性為「架構設計 > 型別/Lint > 測試 > 文字規則」，不依賴人工 Review。
#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：單次糾錯轉為永久防線，具工程複利。
* **劣勢與成本 (Cons & Overheads)**：前期建置夾具與驗證技能成本較高。
* **選型建議**：常態導入 `/deslop`、`/benchmark-checklist` 與防呆階梯；無人 `/autopilot-full` 僅限沙盒可回滾任務。

## 總結與結論
* **核心技術洞察 1**：稀缺的不是產碼速度，而是**可自動執行且隔離的驗證介面**——「Done is an artifact, not a sentence」。
* **核心技術洞察 2**：多代理可靠性源自**寫作與驗證權的異質分離**，杜絕單模型自寫自審。
* **核心技術洞察 3**：Prompt 規則最脆弱，團隊應以 `/correct` 將重複失誤沉澱為型別、Lint 與自動化測試。

**Source URL:** https://www.youtube.com/watch?v=UXcMa3fOHXk
