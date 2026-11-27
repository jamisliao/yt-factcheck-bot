---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261123
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=IMSYKloMFrE"
original_title: "Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead)"
channel: "Jay E | RoboNuggets"
video_id: "IMSYKloMFrE"
duration: "未知長度"
domain: "AI工程"
---

# Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead) (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/IMSYKloMFrE/maxresdefault.jpg)

原始來源與影片：[Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead)](https://www.youtube.com/watch?v=IMSYKloMFrE) | 創作者：Jay E | RoboNuggets

---

## SOURCE | 資訊源評估
* **準確性**: 中高 - 核心論點高度吻合 Anthropic 工程師 Barry Zhang 與 Boris Cherny 公開發表；惟夾帶社群行銷並將 6 級誤稱為 Level 7。
* **易理解性**: 高 - 以「晶片 / OS / App」類比搭配 L0–L6 階梯，易於跨團隊吸收。
* **觀看策略建議**: 精讀 `[00:00-05:30]` 架構類比與 `[10:21-16:05]` 進階技能及消融測試；`[08:25-09:10]` 行銷段可略過。

## NAPKIN | 餐巾紙
* **一句話**：停止為單一任務重複建造孤立代理人，改以單一通用 Agent Harness 為 OS，掛載可攜式、漸進式揭露的 `SKILL.md` 作為應用程式。
* **餐巾紙公式**：
$$\text{系統產出} = \frac{\text{通用基礎模型} \times \text{按需載入的專業技能}}{\text{提示詞債務 (Hobbling)} + \text{多代理協調熵增}}$$
> **公式白話解析**：產出取決於模型乘上精準載入的領域技能，但會被過時死板規則與多代理人協調成本稀釋。
* **行動觸發**：盤點現有客製化 Agent 或冗長 `CLAUDE.md`，執行無技能對照測試（Ablation），將有效程序抽離為開放標準 `SKILL.md` 資料夾。

### 餐巾紙草圖
```text
┌──────────────────────────────
│ [L3] Skills (App)     : 資料夾 (SKILL.md + 腳本/資源)
│        ▲ 漸進式動態載入 (Progressive Disclosure)
│ [L2] Agent Harness(OS): Claude Code / 系統提示 + 記憶
│        ▲ 統一管理上下文、檔案系統與工具迴圈
│ [L1] Model (晶片)     : Claude Opus 5.5 / Fable 5.2
└──────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 為何堆砌專用 Agent 難以管理，且隨模型升級應如何規模化注入領域知識？
* **核心答案**: 通用代理底座已具跨領域能力，應以單一 Harness 搭配開放標準 Skills（Skill-maxing），並定期清理過時約束。
* **論證結構**: 權威實踐引入 ➔ 硬軟體類比 ➔ 開放標準生態 ➔ L0–L6 階梯 ➔ 逆向減法治理。

### 章節/時間軸骨架
1. **[00:00] 範式轉移**: 模型＝晶片、Agent＝OS、Skill＝App，破除「百代理迷思」。
2. **[02:10] 結構與開放標準**: 解剖 `SKILL.md` 資料夾、三層架構及跨 70+ 平台標準化。
3. **[05:30] L0–L3 生成光譜**: 跳過手寫（L0），以 `skill-creator`（L1）、對話提煉（L2）與錄屏（L3）建置技能。
4. **[10:21] L4–L5 多樣性與市集**: 資料庫指標、Artifact、定義型技能（`/grill-me`）及 `skills.sh`。
5. **[13:33] L6 模型阻礙（Hobbling）**: 引述 Boris Cherny 定期刪除舊規則並大砍 80% 系統提示詞。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌──────────────────────────────
│ 通用 Agent Harness 已具跨領域工具與檔案執行能力
│   ─▶ 瓶頸在缺乏可攜領域知識，而非缺乏專屬 Agent
│   ─▶ 透過 SKILL.md 漸進載入 + 開放標準跨平台重用即可勝任
│   ─▶ 但前沿模型進化後，舊規則反成 Hobbling，須定期消融減法
└──────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[01:32] 單一工作區實證**: 講者於 Claude Code 僅維持單一工作區 `Robo`（60 萬個檔案），不拆分多代理。
2. **[04:46] 開放標準規模**: Skills 推出一年獲逾 70 個平台（ChatGPT、Cursor、Copilot、Codex）支援，實現跨供應商可攜。
3. **[15:40] 系統提示詞大砍 80%**: Boris Cherny 團隊削減 80% 系統提示詞，證實過度防呆規則反成高能力模型天花板。

### ASR 聽力同音字/專業術語校正表
* **[00:00] 原始字幕誤識**：`Entropic` ➔ **更正**：`Anthropic`（說明：Claude 開發商）
* **[01:32] 原始字幕誤識**：`Barry Jean` ➔ **更正**：`Barry Zhang`（說明：Anthropic 工程師，Agent Skills 核心講者）
* **[02:18] 原始字幕誤識**：`skill.md` ➔ **更正**：`SKILL.md`（說明：開放標準規定之全大寫入口檔名）
* **[03:36] 原始字幕誤識**：`Claude.md` / `cloud.md` ➔ **更正**：`CLAUDE.md`（說明：Claude Code 專案脈絡檔）
* **[06:57] 原始字幕誤識**：`animations` ➔ **更正**：`automations`（說明：口誤，指日常自動化流程）
* **[12:14] 原始字幕誤識**：`GrillMe by BadPoka` ➔ **更正**：`/grill-me` by `Matt Pocock`（說明：`mattpocock/skills` 規格詰問技能）
* **[13:42] 原始字幕誤識**：`Boris Journey` ➔ **更正**：`Boris Cherny`（說明：Claude Code 創造者與技術負責人）

### 事實主張提取與全聯網查證對照矩陣

* **[01:32] 事實主張 1：Barry Zhang 主張以晶片/OS/App 類比模型/Agent/Skills，停止為單一任務建置新 Agent。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Barry Zhang 與 Mahesh Murag 於《Don't Build Agents, Build Skills Instead》提出此類比，主張以模組化資料夾擴充通用代理人。
  - **佐證來源**：[Anthropic Engineering](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEuQ7k5e7LZX_4C1Z0mUIKwoOiczE6FodVTDaTiluw6EyY_YDm75Ml_lyWUaeJNvoaD91vgJ-5kSJ3vLHJvbRFGBkrgDoAF5hTgey7vXrrhV4wKnvGpyzE4ZIfWS0VUrD3U4KNy-f6k39a9EjtSmMDKDwgv94o0hUOUiQxbrWZJae9qtjwZ14-RPxrWoU_0)

* **[04:39] 事實主張 2：Skills 於 2025/10 推出，現成為逾 70 個 AI 平台採用的開放標準。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Anthropic 於 2025/10 推出、12 月開源規格（`agentskills.io`）；2026/10 獲逾 70 平台支援並捐贈給 Linux 基金會 AAIF。
  - **佐證來源**：[Agent Skills Spec](https://agentskills.io/specification)

* **[09:37] 事實主張 3：Claude 桌面端支援「Record a skill」錄製螢幕與旁白生成技能。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Claude 桌面版（Mac Cowork）支援 `+` 選單錄製螢幕與鍵鼠操作，結合語音講解編譯為技能。
  - **佐證來源**：[Claude Help Center](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFgR5mOHHFDOi6agDdg3By37wBVHyKxZ2B6HY0gVc25-RnOuy02zsN7sDl0dkwmBB0_d4nIkD6_0iTPOCHlihnpF2QUEnxF0DXeWjABBU8QGDpy8vCew5hzXWYF-MwtsvW7Z5xiAitzS_dSSk0pooPIpTGDnUENlHVA5MEcRicJ-yo=)

* **[12:58] 事實主張 4：Vercel 建立 `skills.sh` 目錄；Matt Pocock 發布 `/grill-me`。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Vercel Labs 營運 `skills.sh` 與 `npx skills` CLI；`mattpocock/skills` 確含 `/grill-me` 決策樹詰問技能。
  - **佐證來源**：[Vercel Skills](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEkEJN7AWlAYtJtv-pjZNqO7ZgZvHEHEYyInsXNYCXK7Ny0NRw3tn5X7IxKSudJT3p8ZGZUybfWfCp8Xltkwr-p6n6paqOVZSQ1Ke41WZ0gjZEaQ5HITWODY5xqY7BVkUXPe8YB)

* **[13:42] 事實主張 5：Boris Cherny 建議每半年刪除 `CLAUDE.md` 與技能；針對 Opus 5.5 與 Fable 團隊曾砍掉 80% 系統提示詞。**
  - **查核評級**：【⚠️ 部分不符 / 缺乏脈絡】
  - **查核事實說明**：Boris Cherny 於 YC 訪談確曾建議每半年清理設定並提及削減 80% 提示詞，但 **80% 削減最初針對 Opus 5 世代實驗**（早於 2026/09 Opus 5.5 與 2026/11 Fable 5.2）；實務上屬消融測試而非永久盲刪。
  - **佐證來源**：[YC Boris Cherny](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7dXU1_zmmCiPNK6vp-kzc-QCYs4eVSaZGFPsxTJacmzc3BiSkCv08IaJucdp6Wqelwm_5iGfKgxIGLuZvfD5Setl-eukemoOAdi3F3DcrEEQqeU1ZeEtbGhUoMYP0id3hLASbvQzvQ13TFIiE4akVGweIeBfjxaz5HhqYIZIVYHB38OBFXhI_eJPk)

### 隱形假設與邊界條件
* **隱形假設**: 預設單一高權限代理人能存取全部本機檔案，且無須多租戶隔離。
* **邊界條件 (失效場景)**:
  * **權限隔離**：跨部門無法共用記憶與工作區，須依 RBAC 切分沙盒微代理。
  * **路由碰撞**：掛載數百個 Skills 時，扁平 YAML `description` 掃描會引發誤觸與膨脹。
  * **強合規交易**：不可逆金融狀態變更須退回確定性程式碼管線，不能僅靠 Markdown。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 低估 60 萬檔案單一工作區的檢索延遲，且對從 `skills.sh` 載入外部腳本的供應鏈風險（Prompt Injection / RCE）著墨過淺。
* **知識連接**: 與 UNIX 哲學（通用殼層 + 可組合工具）及 Rich Sutton「苦澀的教訓」（算力淘汰人工啟發式規則）同構。
* **行動觸發**: 建立 **Skill 消融 CI 週期**，隨模型升級對比「有 vs. 無 Skill」評測，淘汰冗餘步驟並將硬邏輯下沉為腳本。

### 留白提問 (Guided Reflection)
* **提問 1**：當 Skill 庫擴張至 300+ 個時，如何避免啟動載入大量 `description` 造成上下文稀釋？
  * **架構師視角 (引導思路)**：改採**階層式技能路由（Hierarchical Routing）**：先以領域標籤或輕量向量檢索篩出 Top-K 候選，再注入完整 `description` 決策，並設定負向觸發邊界（Negative Triggers）。
* **提問 2**：如何區分「補償舊模型缺陷的 Hobbling 補丁」與「不可妥協的業務不變量」？
  * **架構師視角 (引導思路)**：二分過程引導（How-to）與契約驗證（What）。分步思考規則應隨新模型定期刪除測試；涉及合規與不可逆操作的規則，應轉化為 `scripts/` 內的確定性自動化測試。

### 跨域映射
* 在 **雲端原生架構**，這叫 **Sidecar / Wasm 外掛模式**（底座標準化，能力熱插拔）
* 在 **機器學習工程**，這叫 **消融實驗 (Ablation Study)**（剝離人工特徵以驗證模型上限）

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[00:09] 硬體與軟體的架構類比**
   * *「The chip powering that computer is the AI model, while the operating system you use to harness that chip is the agent. And the apps you install on top of your OS are the skills.」*
   * **推薦理由**: 精準切分模型、Harness 與 Skills 的三層職責邊界。
2. **[15:40] 模型演進與 Hobbling**
   * *「Boris even has a name for this which is hobbling... they actually cut Claude Code's system prompt by 80%.」*
   * **推薦理由**: 揭示提示詞債務（Prompt Debt）反噬高能力模型的本質。

## STRUCTURE MAP | 全片架構結構圖
```text
┌──────────────────────────────
│ [痛點] 多獨立 Agent 碎片化 ─▶ [解法] 單一 Harness + SKILL.md
│   ├─ 規範: YAML 元資料 + Markdown + scripts/ (漸進式揭露)
│   ├─ 生產: L1 skill-creator -> L2 對話提煉 -> L3 錄屏教學
│   ├─ 拓撲: L4 資料庫/Artifact/定義型 -> L5 skills.sh 生態
│   └─ 治理: L6 無技能消融測試 (消除 Hobbling，大砍過時提示)
└──────────────────────────────
```

---

# Anthropic's Engineers Stopped Building AI Agents (Here's What They Build Instead) (Architectural Deep Dive)

## 前言/背景
過去業界常為每個需求打造獨立 Agent，卻陷入提示詞重複維護與上下文孤島的泥淖。隨著模型推理與工具呼叫趨於通用，Anthropic 推動以單一 Agent Harness 搭配模組化「Skills」取代多代理膨脹。

## 章節詳細技術拆解

### 1. 開放標準結構與漸進式揭露（Progressive Disclosure）
依據 `agentskills.io` 規範，Skill 為可透過 Git 版控的標準目錄：
```text
proposal-gen/
├── SKILL.md       # 必要：Frontmatter (<=1024 字元描述) + 指令
├── scripts/       # 選用：確定性腳本 (Python/Bash)
├── references/    # 選用：參考範例與領域知識
└── assets/        # 選用：字體與靜態範本
```
Harness 採**三階段載入**控管 Token：(1) **探索層**僅讀 `name`（≤64 字元）與 `description`（約 100 tokens）；(2) **激活層**語意命中後載入 `SKILL.md` 正文；(3) **執行層**按需讀取 `references/` 或執行 `scripts/`。
```yaml
---
name: customer-proposal
description: 將通話逐字稿轉為品牌提案 PDF。於產出商務提案時觸發。
allowed-tools: Bash(python:*) Read Write
---
```
#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：大幅降低初始上下文佔用；跨 70+ 平台可攜，避免廠商鎖定。
* **劣勢與成本 (Cons & Overheads)**：自然語言觸發具機率性誤差；載入未審查外部 `scripts/`（`npx skills add`）具 RCE 風險。
* **選型建議**：適用知識密集與半結構化流程；強合規交易仍應採確定性程式碼管線。

### 2. 非步驟型技能與提示詞消融治理（Ablation）
進階實踐將 Skill 延伸至非 SOP 型態：**資料庫指標型**（封裝查詢腳本與索引路徑）、**Artifact 型**（鎖定設計 Token 與轉檔腳本）及**詰問型**（如 `/grill-me` 先掃描 Codebase 再沿決策樹釐清需求）。針對 Opus 5/5.5 與 Fable 5.2 等新模型，應定期執行「無技能對照實驗」，剝離舊模型缺陷補丁，僅保留經評測驗證的契約護欄。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：將隱性經驗轉為可版控資產；消融測試釋放新模型自主規劃潛力並降低延遲。
* **劣勢與成本 (Cons & Overheads)**：缺乏自動化 Evals 時，貿然刪減易引發邊緣案例迴歸。
* **選型建議**：建立「模型升級 ➔ 零技能基準測試 ➔ 僅補回失敗護欄」的工程閉環。

## 總結與結論
* **核心技術洞察 1（架構收斂）**：單一通用 Harness 搭配 `SKILL.md` 開放標準累積領域資產，勝過維護脆弱多代理叢集。
* **核心技術洞察 2（混合確定性）**：善用漸進式揭露控管上下文，並將關鍵邏輯與驗證下沉至 `scripts/` 確定性執行。
* **核心技術洞察 3（逆向減法治理）**：提示詞具半衰期，定期消融測試才能消除 Hobbling，將模型智商紅利轉化為產出。

**Source URL:** https://www.youtube.com/watch?v=IMSYKloMFrE
