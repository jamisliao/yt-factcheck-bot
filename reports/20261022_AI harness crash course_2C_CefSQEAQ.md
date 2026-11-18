---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261022
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=2C_CefSQEAQ"
original_title: "AI harness crash course"
channel: "Google Cloud Tech"
video_id: "2C_CefSQEAQ"
duration: "09:22"
domain: "AI工程"
---

# AI harness crash course (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/2C_CefSQEAQ/maxresdefault.jpg)

原始來源與影片：[AI harness crash course](https://www.youtube.com/watch?v=2C_CefSQEAQ) | 創作者：Google Cloud Tech

---

## SOURCE | 資訊源評估
* **準確性**: 高 - 主講人為 Google Cloud 技術推廣工程師 Annie Wang。內容深度吻合 Google 開源 Agent Development Kit (ADK) 規範、Anthropic Model Context Protocol (MCP) 標準及 OWASP LLM 安全防禦指引。
* **易理解性**: 高 - 以「新增 CSV 匯出按鈕」為單一線索貫穿全片，將抽象的 Harness 控制平面拆解為記憶、工具、安全與評估四維模組。
* **觀看策略建議**: 適合欲超越 Prompt Engineering 並著手建構企業級自主代理人（Autonomous Coding Agent）之架構師精讀，建議將焦點置於狀態持久化解耦與沙盒零信任安全設計。

## NAPKIN | 餐巾紙
* **一句話**：大語言模型僅是無狀態的推論核心，唯有封裝了狀態記憶、標準化工具流程、沙盒隔離與閉環評估的「AI Harness」，才是賦予其自主工程生產力的系統本體。
* **餐巾紙公式**：
$$\text{Production Agent} = \mathcal{M}_{\text{LLM}} \oplus \mathcal{H}_{\text{Harness}}\left(\mathcal{S}_{\text{Context/State}} + \mathcal{T}_{\text{MCP/Graph}} + \mathcal{R}_{\text{Sandbox/Sec}} + \mathcal{E}_{\text{Eval}}\right)$$
> **公式白話解析**：可交付生產的自主代理人並非單靠大語言模型（$\mathcal{M}_{\text{LLM}}$）的智慧，而是模型與外圍 AI Harness（$\mathcal{H}$）的緊密協同。Harness 必須同時支撐對話與鍵值狀態管理（$\mathcal{S}$）、標準化工具協定與圖形排程（$\mathcal{T}$）、運行時沙盒與權限防禦（$\mathcal{R}$），以及確定性與語意結合的三重評估閉環（$\mathcal{E}$）。
* **行動觸發**：立即檢視現有 Agent 專案，將對話歷史重構為 Session（會話軌跡）、State（結構化鍵值暫存簿）與長效記憶三層解耦架構。

### 餐巾紙草圖
```text
┌──────────────────────────
│ [使用者需求 User Request: "Add CSV Export"]
│       │
│       ▼
│ ┌──────────────────────────────────────────
│ │ AI Harness (控制平面軟體 Scaffolding)
│ │
│ │ ├─ 1. Context & Memory: Session (日誌) | State (暫存簿) | Long-Term (偏好)
│ │ ├─ 2. Tools & Workflows: MCP Client ──> MCP Servers | ADK Graph (平行測試)
│ │ ├─ 3. Runtime & Security: 沙盒容器隔離 | 軟體權限攔截 | 敏感操作人工確認
│ │ └─ 4. Agent Evaluation: 確定性程式碼斷言 | LLM-as-a-Judge | 人工體驗審查
│ │
│ │       ▲ (測試結果 / 反饋數據)  │ (Function Call / Prompt 封裝)
│ │       │                        ▼
│ │ ┌──────────────────────────────────────
│ │ │ Foundation LLM (推論核心: 程式碼生成與決策)
└──────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 為何具備強大程式碼生成能力的 LLM 無法直接端到端交付專案任務？如何設計軟體架構彌合模型與真實世界的鴻溝？
* **核心答案**: 打造外圍「AI Harness」控制平面，負責提供專案上下文、維護應用狀態、標準化對接工具、防禦提示注入並建立自動驗證修復閉環。
* **論證結構**: 實務案例驅動之演繹法（由 CSV 匯出功能案例導出模型局限，層層展開四大支柱架構）。

### 章節/時間軸骨架
1. **[00:00] Harness 定義與核心問題**: 模型缺乏專案存取權限與執行反饋，需 Harness 作為環境通訊軟體層。
2. **[01:19] 四維架構藍圖**: 提出上下文與記憶、工具與執行流程、運行時安全與隱私、代理人評估四大面向。
3. **[01:39] 第一支柱：上下文與記憶**: 解析 Google ADK 中 Session、State 與 Long-Term Memory 的層級職責。
4. **[03:34] 第二支柱：工具與執行流程**: 探討 Python 函式、MCP 通用協定與 ADK 圖形工作流程之平行測試與重試限制。
5. **[05:18] 第三支柱：運行時環境與安全**: 闡述沙盒隔離、間接提示注入本質、軟體層強制權限閘門與人工審核。
6. **[07:26] 第四支柱：代理人三重評估**: 剖析確定性斷言、LLM-as-a-Judge 語意品質與人工體驗審查的混合策略。
7. **[09:12] 總結與行動建議**: 強調 Harness 才是將 LLM 轉化為穩定軟體生產力的工程核心。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌──────────────────────────
│ [前提 1: LLM 是無狀態純文字計算單元] 無檔案讀寫、終端機執行與持久化能力
│       │
│       ▼
│ [前提 2: 軟體工程依賴閉環互動與驗證] 需讀取環境、捕捉錯誤日誌並動態自我修正
│       │
│       ▼
│ [結論: 必須以 AI Harness 作為控制平面] 由外部程式碼強制落實記憶、工具、安全與評估
└──────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[00:45-01:18] 自主除錯反饋迴圈實證**: 模型提交程式碼後，Harness 執行測試並回報遺漏一筆顧客紀錄，驅使模型反覆排查修正，印證閉環由 Harness 主導。
2. **[02:22-02:40] 結構化 Key-Value State 實測**: 將「僅匯出姓名與信箱」寫入 State 字典，後續程式碼直接存取，消除對話全文遍歷帶來的 Token 浪費與注意力分散。
3. **[04:34-04:54] 非同步平行測試驗證**: 程式碼變更後，Harness 經由 Graph 同步啟動單元測試與端到端瀏覽器測試，兩者通過才放行至審查階段。
4. **[06:05-06:55] 外部檔案提示注入攻防**: 當專案檔案內藏惡意指示時，依靠提示詞防範必然失守，必須由 Harness 在軟體層攔截網路連線與憑證存取。
5. **[07:42-08:25] 確定性與 LLM-as-a-Judge 分工**: 以自動化腳本驗證 10 筆資料完整性（確定性），另派獨立模型評估回覆之清晰度（質化評估）。

### ASR 聽力同音字/專業術語校正表
* **[03:12] 原始字幕誤識**：`another expert` ➔ **更正**：`another export`（說明：講者接續討論 CSV 匯出功能，ASR 誤將 export 辨識為 expert）。
* **[03:39] 原始字幕誤識**：`next in need a way` ➔ **更正**：`next it needs a way`（說明：英語口語連音導致文法殘缺）。
* **[03:49] 原始字幕誤識**：`A tool has applied the edit` ➔ **更正**：`A tool has to apply the edit`（說明：指工具必須去套用編輯，ASR 誤轉為完成式）。
* **[04:55] 原始字幕誤識**：`ADK’s graph workflows ADK’s graph workflows` ➔ **更正**：`ADK’s graph workflows`（說明：講者口語重複疊詞校正）。
* **[06:06] 原始字幕誤識**：`Your agent with a repository file` ➔ **更正**：`Your agent reads a repository file`（說明：補齊遺漏之動詞 reads）。

### 事實主張提取與全聯網查證對照矩陣

* **[02:00] 事實主張 1：Google ADK 內建 Session 與 State 狀態分離機制**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Google 開源之 Agent Development Kit（ADK，包含 Python / Go / TS SDK）以 `SessionService` 為核心，嚴格劃分事件流（`session.events`）與鍵值暫存簿（`session.state`），支援變數動態插值。
  - **佐證來源**：[Google ADK Documentation (adk.dev)](https://adk.dev/)

* **[04:00] 事實主張 2：MCP (Model Context Protocol) 是工具發現與呼叫的通用協定**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Anthropic 於 2024 年底公開發布開放標準 Model Context Protocol (MCP)，現已成為業界跨模型連線本地與遠端工具伺服器的主流 JSON-RPC 標準。
  - **佐證來源**：[Model Context Protocol Specification](https://modelcontextprotocol.io/)

* **[04:55] 事實主張 3：ADK Graph Workflows 支援代理人與函式節點、平行處理與重試上限**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：ADK 採用宣告式有向圖拓撲，節點可為 Agent 或純程式碼函式，支援 Fork-Join 平行測試、條件分支及失敗節點的 Max Retries 容錯控制。
  - **佐證來源**：[Google Cloud ADK Guide](https://cloud.google.com/vertex-ai)

* **[06:44] 事實主張 4：單純提示詞無法抵禦間接提示注入，必須由軟體層級強制阻斷**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：OWASP Top 10 for LLMs（LLM01 / LLM02）明確證實自然語言無法兼具指令與資料邊界，任何 Prompt 防護皆可被越獄。唯一安全保證是沙盒隔離、出站白名單與軟體強制存取控制。
  - **佐證來源**：[OWASP Top 10 for LLMs](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

* **[07:34] 事實主張 5：代理人評估涵蓋確定性檢查、LLM-as-a-Judge 與人工體驗三維度**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：LMSYS MT-Bench 與 NeurIPS 2023 研究確立了該三元評估典範：確定性驗證程式碼與功能邊界，評估模型審核自然語言語意品質，人工驗收則覆蓋邊緣互動體驗。
  - **佐證來源**：[LMSYS MT-Bench (NeurIPS 2023)](https://arxiv.org/abs/2306.05685)

### 隱形假設與邊界條件
* **隱形假設**: 假設底層 LLM 具備穩定的 Tool Calling 格式遵循能力；假設沙盒啟動開銷極低且測試具備可重現性。
* **邊界條件 (失效場景)**:
  * **上下文毒化**: 連續除錯失敗使錯誤堆疊填滿 Context，引發模型幻覺固化，僅設重試上限無法恢復，需搭配快照回滾（Rollback）。
  * **並行狀態競爭**: Graph Workflows 平行分支若同時寫入共享 State，將遭遇並行更新遺失（Lost Update）。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 輕描淡寫了跨對話長期記憶的衰減衝突與過期淘汰難題；亦迴避了工業級專案在沙盒中冷啟動與同步大型相依環境的高昂代價。
* **知識連接**:
  * **作業系統微核心 (Microkernel)**: LLM 相當於 CPU，AI Harness 則是 OS，負責排程、虛擬分頁（Context）、驅動介接（MCP）與安全隔離（Sandbox）。
  * **閉環反饋控制 (Closed-Loop Controller)**: Harness 是感測器（測試）與執行器（編輯器）間的控制器，動態收斂系統誤差。
* **行動觸發**: 禁止 AI 腳本直接於宿主機執行未受限 Shell 指令，強制引入容器沙盒與出站網路白名單；將高確定性邏輯全面改以單元測試硬性卡控。

### 留白提問 (Guided Reflection)
* **提問 1**：當代理人陷入連續修復死循環，你是讓它在污染的 Session 中掙扎，還是具備回滾至上一 Checkpoint 的狀態機制？
  * **架構師視角 (引導思路)**：應將 Git Commit 與狀態圖節點綁定。連續出錯時 Harness 應執行 `git reset --hard` 並截斷對話歷史，僅注入精煉的「反思提示」後重啟分支。
* **提問 2**：在微服務大規模開放 MCP 伺服器的生態下，如何防止惡意 MCP Server 透過工具描述欄位進行隱蔽式間接注入？
  * **架構師視角 (引導思路)**：Harness 作為 MCP Client 必須內建 Schema 語意防護閘道，對載入之 Tool Schema 實施靜態符號分析與角色存取控制（RBAC），嚴禁盲目信任外部描述。

### 跨域映射
* 在 **作業系統 (OS)**，這叫 **微核心架構 (Microkernel) 與虛擬位址保護 (Address Space Protection)**
* 在 **航空工程 (Aerospace)**，這叫 **線傳飛控系統 (Fly-By-Wire) 的飛行包線保護機制**

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[00:30-01:18] 模型無法單兵作戰：Harness 的本質閉環**
   * *「You need software around the model to make those things happen. And that software layer is what we call the AI harness.」*
   * **推薦理由**: 一針見血戳破「模型萬能論」迷思，確立現代 AI 軟體工程「Model 負責推論，Harness 負責邊界」的典範。
2. **[06:44-06:56] 提示注入防禦的軟體強制本質**
   * *「Those controls need to be enforced by software. Simply telling the model to be careful isn't enough.」*
   * **推薦理由**: 全片最具警示意味的金句，明確指出資安底線必須由作業系統與程式碼層級物理防線捍衛，絕不可寄託於提示詞。

## STRUCTURE MAP | 全片架構結構圖
```text
┌──────────────────────────
│ AI Harness Architecture
│ ├─ [輸入端] 使用者任務 (CSV Export Task)
│ ├─ [Context & Memory]
│ │    ├─ Session: 原始對話軌跡 (Transcripts)
│ │    ├─ State: 結構化暫存字典 ({"columns": [...], "status": "testing"})
│ │    └─ Long-Term Memory: 蒸餾偏好資料庫 (Distilled Preferences)
│ ├─ [Tools & Workflows]
│ │    ├─ 工具協定: 本地函式 + MCP (Model Context Protocol)
│ │    └─ 編排引擎: ADK Graph Workflows (平行測試與 Retry Limits)
│ ├─ [Runtime, Security & Privacy]
│ │    ├─ 沙盒隔離: 容器虛擬化、網路出站限制、合成資料隔離
│ │    └─ 軟體安全: 權限攔截閘門、提示注入防護、人工確認 (HITL)
│ └─ [Agent Evaluation]
│      ├─ 確定性測試: 單元測試與檔案比對 (Deterministic Checks)
│      ├─ 裁判模型: LLM-as-a-Judge 語意品質審查
│      └─ 人工複審: Human Evaluation 介面體驗評估
└──────────────────────────
```

---

# AI harness crash course (Architectural Deep Dive)

## 前言/背景
大語言模型若無外部軟體系統包覆，僅是一個無狀態的純文字機率映射器。在企業級軟體開發中，放任模型直接操作環境會引發上下文膨脹、工具呼叫失控與遠端程式碼執行等致命威脅。Google Cloud 提出的「AI Harness」工程典範，將 AI Agent 定位為「以模型為推論引擎的有限狀態機」，透過將外圍設施標準化，建構出企業級生產系統的落地基石。

## 章節詳細技術拆解

### 主題 1：多層級狀態管理架構 (Session vs. State vs. Long-Term Memory)
將所有上下文塞入單一 Chat History 會導致 Context Window 耗盡與注意力衰減。Harness 透過三層儲存結構實現上下文解耦：

```text
┌──────────────────────────
│ Session: 保真事件紀錄流 (User, Model, ToolCall, ToolResult)
│   │
│   ├──> [即時提取] ──> State: 鍵值暫存簿 ({"status": "ready", "columns": [...]})
│   │
│   └──> [離線蒸餾] ──> Long-Term Memory: 跨對話持久化偏好 ({"chart": "mermaid"})
└──────────────────────────
```

* **Session（會話軌跡）**：具備時序完整性的事件日誌（Event Sourcing），完整記錄使用者指令、模型 Function Call 與工具回傳結果，專供審計與短期除錯。
* **State（應用暫存簿）**：結構化且可變的 Key-Value 暫存區。應用邏輯可直接以 $O(1)$ 複雜度存取中間狀態（如「已確認顧客欄位」），消除模型全文檢索負擔。
* **Long-Term Memory（長效記憶庫）**：由背景排程從已完結會話中萃取之實體與偏好，新任務啟動時依據語意相關度按需檢索載入。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：大幅壓縮單次推論 Token 開銷；消除長文本搜尋歧義；支援會話跨日持久化。
* **劣勢與成本 (Cons & Overheads)**：需維護分散式狀態儲存中介軟體；並行存取時易產生競爭條件。
* **選型建議**：多輪次交互或涉及精確約束傳遞時，必須引入結構化 State，嚴禁單靠對話歷史漫遊。

---

### 主題 2：工具標準化協定 (MCP) 與非循環有向圖 (DAG) 編排
自主代理人的能力由工具決定，穩定度則取決於工作流程編排。Harness 透過 MCP 與 Graph Workflows 兼顧擴充性與可控性：

```text
┌──────────────────────────
│ [Coding Agent 節點] ──> 產生變更
│       │
│       ▼
│ [Fork-Join 平行測試]
│   ├─ 單元測試 (Unit Test)
│   └─ 端到端瀏覽器測試 (E2E Browser Test)
│       │
│   [條件閘門] ──(任一失敗)──> [重試計數器 +1] ──> 灌回失敗日誌 (超限則中斷報警)
│       │ (全數通過)
│       ▼
│ [進入 Review 審查節點]
└──────────────────────────
```

* **MCP (Model Context Protocol)**：透過統一的 JSON-RPC 規範標準化工具與資源介面，實現 Harness 與外部服務（建置日誌、資料庫）完全解耦。
* **ADK Graph Workflows**：以宣告式有向無環圖限制執行路徑，支援平行分支（Fork-Join）大幅降低驗收耗時，並透過 Retry Limits 杜絕無限迴圈。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：平行驗證縮減端到端延遲；確定性分支防止模型自主偏離軌道。
* **劣勢與成本 (Cons & Overheads)**：前期流程圖設計較繁瑣；在非結構化探索任務中靈活性不如純 ReAct。
* **選型建議**：生產級程式碼變更與系統部署必須採用 Graph 拓撲；僅早期開放性調研可使用動態路由。

---

### 主題 3：零信任運行時邊界、沙盒隔離與間接提示注入防禦
任何允許模型操作專案與指令的架構均為高危攻擊面。專案檔案或第三方相依套件皆可能暗藏間接提示注入：

* **沙盒隔離 (Sandboxing)**：程式碼執行與測試必須封閉在唯讀根目錄之容器內，阻斷外部網路訪問，並掛載合成測試資料以防隱私外洩。
* **軟體層強制邊界 (Software Enforcement)**：將外部檔案標記為 Untrusted Data，資安防禦完全落實於應用程式與作業系統核心層，嚴禁依賴 Prompt 進行安全約束。
* **敏感操作人工確認 (Human-in-the-Loop)**：高風險動作（如程式庫發布、資料庫異動）強制暫停並要求人工簽核授權。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：徹底限縮惡意注入之破壞半徑；具備確定性安全邊界。
* **劣勢與成本 (Cons & Overheads)**：沙盒啟動與相依隔離增加環境初始化耗時；人工介入降低全自動化流暢度。
* **選型建議**：凡具備 Shell 執行或檔案寫入能力之系統，沙盒與出站網路限制為強制不可妥協項。

---

### 主題 4：工程化三重評估體系 (Deterministic + LLM-as-a-Judge + Human Review)
代理人宣告「Done」不代表品質合規，必須建立三層檢驗網：

| 評估維度 | 檢驗核心 | 實作手段 | 成本與延遲 | 適用情境 |
| :--- | :--- | :--- | :--- | :--- |
| **確定性評估** | 邏輯正確性、欄位規格、單元測試 | pytest、JSON Schema 比對、檔案斷言 | 極低 / 毫秒級 | 功能完整性、編譯建置、資料產出比對 |
| **LLM-as-a-Judge** | 說明清晰度、語意品質、合規審查 | 獨立裁判模型 + 標準評分規準 (Rubric) | 中等 / 秒級 | 最終回覆文字、程式碼可讀性、操作指引 |
| **人工審查** | 使用者體驗 (UX)、介面互動佈局 | 人工驗收與操作體驗盲測 | 極高 / 分鐘至小時 | 關鍵互動功能改版、端到端流程首次驗收 |

* **原則**：確定性優先，能寫單元測試者絕不交由 LLM 判斷；LLM-as-a-Judge 需定期抽樣與資深工程師人工評分校準一致性。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：兼具邏輯嚴謹度與質化文字評審效率；防止二次幻覺溜入生產。
* **劣勢與成本 (Cons & Overheads)**：需額外維護裁判評分標準與單元測試案例庫。
* **選型建議**：CI/CD 全自動階段執行 100% 確定性評估 + 抽樣裁判評分，正式發布前結合人工驗收。

---

## 總結與結論
* **核心技術洞察 1：LLM 是 CPU，AI Harness 是作業系統**
  模型僅提供運算智慧，Harness 才是賦予其環境存取、行程管理、記憶體映射與安全防護的軟體控制平面。
* **核心技術洞察 2：以確定性架構約束非確定性模型**
  切忌以更長、更繁瑣的提示詞試圖解決穩定度問題。應以 MCP 標準協定、DAG 狀態圖、容器沙盒與單元測試等傳統軟體工程手段，建構確定性防護網。
* **核心技術洞察 3：狀態管理與安全邊界決定生產落地極限**
  企業級自主代理人的真正競爭力，在於 Session / State / Memory 三層結構的精準掌控，以及面對間接提示注入時堅不可摧的軟體層物理防線。

**Source URL:** https://www.youtube.com/watch?v=2C_CefSQEAQ
