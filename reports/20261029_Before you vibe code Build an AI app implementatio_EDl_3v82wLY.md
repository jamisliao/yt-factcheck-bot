---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261029
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=EDl_3v82wLY"
original_title: "Before you vibe code: Build an AI app implementation plan"
channel: "Google Cloud Tech"
video_id: "EDl_3v82wLY"
duration: "未知長度"
domain: "AI工程"
---

# Before you vibe code: Build an AI app implementation plan (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/EDl_3v82wLY/maxresdefault.jpg)

原始來源與影片：[Before you vibe code: Build an AI app implementation plan](https://www.youtube.com/watch?v=EDl_3v82wLY) | 創作者：Google Cloud Tech

---

## SOURCE | 資訊源評估
* **準確性**: 高 - Devin Chase 結合 Gemini 與 Antigravity，論證嚴謹。
* **易理解性**: 高 - 以教練 App 展示規格審查與階段閘門落地方案。
* **觀看策略建議**: 適合受困於 Vibe Coding 維護泥淖者精讀，聚焦元提示審查與閘門防禦。

## NAPKIN | 餐巾紙
* **一句話**：在 Agent 動工前，先以規格審查排除矛盾，並以階段閘門與版本控制建立防禦性實作計畫。
* **餐巾紙公式**：
$$P_{\text{delivery}} = \left( 1 - \epsilon_{\text{hallucination}} \times \Delta_{\text{contradiction}} \right) \cdot \prod_{i=1}^{N} \left( V_{\text{human}}(i) \cdot V_{\text{auto}}(i) \right)$$
> **公式白話解析**：交付成功率取決於消除矛盾與幻覺的程度，並與各閘門人工簽核及自動驗證之連乘成正比；單次衝刺會因錯誤擴散引發崩潰。
* **行動觸發**：交付 Agent 前下達禁令：「禁止寫代碼，比對規格：1. 缺少何資訊？2. 有何矛盾？3. 預設假設與推薦為何？」

### 餐巾紙草圖
```text
┌───────────────────────────────────────
│ [3 Spec Docs] ──> [Gemini: Gaps & Contradiction Audit]
│                       └──> In-place Update (Preserve Attention)
│ [Phase-Gated Plan] ───┴───────────────────────
│   ├── Gate 1: Types & DB Seed   ──> [Human Check 1]
│   ├── Gate 2: Server API & AI   ──> [Human Check 2]
│   ├── Gate 3: State & Runtime   ──> [Human Check 3]
│   └── Gate 4: Assembly & Test   ──> [Auto Healing Loop]
│           └──> [Git Commit Checkpoints]
└───────────────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: Vibe Coding 依賴直覺生碼易因規格漏洞與跨層耦合瓦解，如何以工程規範約束 Agent？
* **核心答案**: 動工前以 LLM 審查矛盾，採原地更新維持凝聚，以四階段閘門與 Git 回滾交付。
* **論證結構**: 痛點反思 ➔ 前期審查 ➔ 注意力拓撲 ➔ 四階段閘門 ➔ 雙重驗證與 Git 閉環。

### 章節/時間軸骨架
1. **[00:00] 目標**: 打造智慧教練 App，提出規格驅動建構理念。
2. **[00:57] 審查**: 下達禁止編碼禁令，審查三份規格遺漏與矛盾。
3. **[02:02] 假設**: 逼出模型隱含偏見與工程最佳實踐。
4. **[03:00] 拓撲**: 基於注意力耗散，決定採原地更新維護文檔。
5. **[04:03] 備份**: 透過暫存備份確保規格修改可逆性。
6. **[04:54] 隔離**: 開闢獨立 Session 隔離雜訊，確立模組化文檔。
7. **[07:05] 閘門**: 揭示單次生成雪崩風險，確立分階段里程碑。
8. **[08:07] 拆解**: 型別資料庫 ➔ API 與 AI ➔ 狀態管理 ➔ 視圖測試。
9. **[09:00] 驗證**: 人工檢查點結合 Antigravity 沙盒自治修復。
10. **[10:03] 版本**: 計畫內建 Git Checkpoint 與回滾機制。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌───────────────────────────────────────
│ 前提 1: LLM 未經審查會依賴預設假設填補空白引發語義漂移
│ 前提 2: 單次衝刺 (One-Shot) 跨層生成使錯誤難以解耦與歸因
│ 前提 3: 文件拓撲結構直接影響自注意力機制聚焦與檢索效能
│    ▼
│ 結論: 編碼前須元提示審查規格，以原地更新與階段閘門驅動交付
└───────────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[01:26] 約束**: 限制「Don't write code. Plans only」，迫使輸出矛盾矩陣。
2. **[02:19] 提問**: 對比預設假設與推薦，揭示偏見與架構推薦差距。
3. **[03:33] 洞察**: 原地更新優於新增附錄，避免跨文件注意力跳轉。
4. **[07:50] 經驗**: 單次生成一旦出錯，型別與 UI 纏繞難以定位隔離。
5. **[08:07] 閘門**: Gate 1（型別 DB）、Gate 2（API 引擎）、Gate 3（狀態業務）、Gate 4（UI 測試）。
6. **[09:09] 沙盒**: Agent 於虛擬瀏覽器真實渲染、模擬互動並自癒修復。

### ASR 聽力同音字/專業術語校正表
* **[00:47] `we design anti-gravity Gemini`** ➔ `we designed in Antigravity, Gemini`（Antigravity 為 Google 官方 Agent 環境，Gemini 為底層模型）
* **[08:07] `canonical types`** ➔ `Canonical Types`（標準型別定義，為領域模型與 API 合約唯一事實來源）
* **[08:33] `gym floor execution`** ➔ `Gym Floor Execution`（健身 App 核心術語，指現場組數計時與調整階段）
* **[09:09] `anti-gravity`** ➔ `Google Antigravity`（Google 官方代理人原生開發平台，具備多 Agent 調度與測試能力）

### 事實主張提取與全聯網查證對照矩陣
* **[00:28] 主張 1：Vibe coding 易失控，需以規格驅動建構約束代理人**：【✅ 查證屬實】Karpathy 於 2025 年提出 Vibe Coding；缺乏合約致漂移，規格驅動（SDD）為主流架構。[Karpathy (2025)](https://twitter.com/karpathy/status/1886192184808247467)
* **[03:33] 主張 2：採「原地更新」比「追加說明文件」更能維持 LLM 注意力效能**：【✅ 查證屬實】研究證實位置偏差存在；原地更新至單一真實來源能維持注意力聚焦。[Liu (2023)](https://arxiv.org/abs/2307.03172)
* **[07:31] 主張 3：軟體實作採「階段閘門與自我驗證」勝過「單次衝刺」**：【✅ 查證屬實】SWE-bench 證實多步無反饋生成錯誤率驟升；階段閘門將錯誤隔離於最小半徑。[SWE-bench](https://arxiv.org/abs/2310.06770)
* **[09:09] 主張 4：Google Antigravity 開發環境可自主在瀏覽器運行、測試並修復錯誤**：【✅ 查證屬實】Antigravity 內建瀏覽器沙盒，Agent 透過 CDP 自主修復。[Google Cloud](https://cloud.google.com/)

### 隱形假設與邊界條件
* **隱形假設**: 規格具領域抽象品質；具架構審查能力；具備確定性檢驗工具（型別檢查、DB 模擬器）。
* **邊界條件**: 探索性 PoC 需求日變精細閘門成負擔；高並發極端負載無法被單機沙盒捕獲需專屬壓測。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 手動備份文檔易失真；輕描淡寫瀏覽器自主修復的 Token 開銷與補丁風險。
* **知識連接**: 雙菱形模型（Double Diamond）；契約式設計（DbC）；反饋控制迴路（Feedback Loop）。
* **行動觸發**: 建立團隊 `spec-audit.prompt.md`；實作計畫綁定階段閘門與 Git Checkpoint。

### 留白提問 (Guided Reflection)
* **提問 1（代理人竄改測試防範）**：架構師視角：建立唯讀測試與不變量約束（Immutable Test Suite），或由獨立 Verifier Agent 驗證。
* **提問 2（長上下文下模組化必要性）**：架構師視角：長上下文解決容量而非信噪比；模組化為 Agent 劃定高密度邊界。

### 跨域映射
* 在 **建築工程** 中，這叫 **施工圖會審與工序驗收（Blueprints Review & Inspection Stages）**。
* 在 **航太工程** 中，這叫 **飛行前檢查清單與分級點火測試（Pre-flight Checklist & Stage Separation）**。

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[02:19 - 02:55] 假設與推薦之認知外化**
   * *「Because I was able to see actually a difference between what my agent would assume versus what they would recommend.」*
   * **推薦理由**: 詢問假設逼出底層偏見，詢問推薦激發架構推理，消除認知鴻溝。
2. **[07:31 - 08:01] 階段閘門與自我驗證架構**
   * *「The recommended approach we have here is what we're calling a phase gated milestone approach with self verification.」*
   * **推薦理由**: 破除單次生成神話，以分層解耦確立代理人標準交付路徑。

## STRUCTURE MAP | 全片架構結構圖
```text
┌───────────────────────────────────────
│ 1. 前期審查: 禁令約束 ➔ 提取遺漏與矛盾矩陣
│ 2. 認知外化: 預設假設 vs. 工程最佳推薦
│ 3. 上下文工程: 原地更新 (單一真實來源) + 模組化
│ 4. 階段閘門:
│    ├── Gate 1: Types & DB Seed ──> 人工簽核
│    ├── Gate 2: Server API & AI ──> 人工簽核
│    ├── Gate 3: State & Runtime ──> 人工簽核
│    └── Gate 4: Assembly & Test ──> 瀏覽器自治修復
│ 5. 版本控制: 閘門綁定 Git Checkpoint 與回滾基準
└───────────────────────────────────────
```

---

# Before you vibe code: Build an AI app implementation plan (Architectural Deep Dive)

## 前言/背景
「Vibe Coding」在非玩具專案易因合約缺失崩潰。本片以教練 App 展示如何以規格驅動理念，在編碼前透過規格審查、拓撲優化、階段閘門與版本控制，打造高可靠 AI 交付流水線。

## 章節詳細技術拆解

### 主題 1：規格前置審查與元提示工程 (Spec Audit & Meta-Prompting)
交付代理人前，首要隱患為未言明假設與規格衝突。
* **負向邊界約束**：下達禁令剝奪 Agent 編碼權限，聚焦邏輯比對（`Don't write code. Plans only.`）。
* **雙軌提問法**：預設假設揭示底層偏好；推薦激發 CoT 輸出最佳實踐。

```markdown
ROLE: Senior Software Architect Reviewer
TASK: Review docs in docs/architecture/. No code/tests.
DELIVERABLES: 1. Missing Info 2. Contradiction Matrix
```

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：零代碼成本暴露架構矛盾，將黑箱轉化為顯式決策。
* **劣勢與成本 (Cons & Overheads)**：前期審查消耗額外 Token 與人工時間。
* **選型建議**：適用於跨層全端專案；單頁腳本可適度精簡。

---

### 主題 2：LLM 注意力拓撲學與文檔工程 (Attention Topology & Single Source of Truth)
規格審查後修訂方式直接影響後續生碼準確率。
* **原地更新 vs. 追加文件**：追加文件易因注意力跳轉漏讀；原地更新確保單一真實來源（Single Source of Truth），最大化注意力聚焦。
* **文檔模組化**：保持 3 份領域規格加 1 份實作計畫，使 Agent 精確加載上下文切片。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：消除跨文件語義衝突並維持注意力聚焦，降低幻覺。
* **劣勢與成本 (Cons & Overheads)**：需維護一致性並透過備份防止歷史覆蓋。
* **選型建議**：AI 代理人專案應落實原地更新與模組化拓撲。

---

### 主題 3：階段閘門式實作計畫架構 (Phase-Gated Implementation Plan)
將設計轉化為動作時，最嚴重反模式是單次衝刺（One-Shot Generation）。
* **複合錯誤雪崩效應**：系統由 $N$ 步組成且單步成功率為 $p$ 時，無缺陷率 $P_{\text{one-shot}} = p^N$ 隨步數增加呈幾何級衰減，且錯誤高度纏繞。
* **四大戰略閘門**：
  - **Gate 1: 基礎底座**：Canonical Types 規範型別與 DB Seed 載入，人工簽核。
  - **Gate 2: API 與 AI 引擎**：REST 端點與 Prompt 管道，單元測試與人工簽核。
  - **Gate 3: 狀態基礎設施**：前端狀態機（Zustand）與現場業務邏輯驗證。
  - **Gate 4: 視圖組裝驗證**：UI 頁面組裝、端到端導覽與瀏覽器自癒修復。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：實現故障隔離（Fault Isolation），每階段產出確定性產物。
* **劣勢與成本 (Cons & Overheads)**：增加管理開銷，需預先撰寫檢驗合約。
* **選型建議**：中大型 AI Agent 專案必備標準架構。

---

### 主題 4：自治驗證閉環與版本控制回滾防線 (Autonomous Verification & Git Rollbacks)
實作計畫必須整合動態環境回饋與版本保護機制。
* **Antigravity 瀏覽器沙盒原理**：啟動 Dev Server 透過 CDP 模擬操作並監控報錯，異常時觸發自癒修復重構代碼。
* **整合 Git Checkpoint**：將 `git commit` 與標籤編為閘門要件，偏離時可一鍵回滾基準線。

```bash
git add . && git commit -m "feat: complete Gate 1 - types & seeds"
git tag checkpoint-gate-1
```

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：提供確定性防線，瀏覽器自癒結合人工審查兼顧效率與品質。
* **劣勢與成本 (Cons & Overheads)**：非同步渲染易引發偶發假陽性，佔用系統資源。
* **選型建議**：推薦於具備複雜前端互動與狀態流之專案。

---

## 總結與結論
* **核心技術洞察 1：用「禁止編碼」建立護城河**。規格完備前下達編碼禁令，透過元提示迫使模型外化決策，以最低成本消除多數跨文件架構矛盾。
* **核心技術洞察 2：上下文拓撲遵循單一真實來源**。將修訂原地更新至對應模組規格，保持規範與計畫職責分離，維繫 Agent 推論精準度。
* **核心技術洞察 3：以階段閘門與 Git 馴服隨機性**。將實作切分為階段閘門，整合人工簽核、沙盒驗證與 Git 提交，方能將不確定的「Vibe」昇華為可穩定交付之工業級軟體。

**Source URL:** https://www.youtube.com/watch?v=EDl_3v82wLY
