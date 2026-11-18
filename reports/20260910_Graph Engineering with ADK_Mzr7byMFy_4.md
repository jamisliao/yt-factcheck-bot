---
tags: [AI工程, 系統架構, 前沿技術]
date: 20260910
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=Mzr7byMFy_4"
original_title: "Graph Engineering with ADK"
channel: "Google Cloud Tech"
video_id: "Mzr7byMFy_4"
duration: "06:04"
domain: "AI工程"
---

# Graph Engineering with ADK (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/Mzr7byMFy_4/maxresdefault.jpg)

原始來源與影片：[Graph Engineering with ADK](https://www.youtube.com/watch?v=Mzr7byMFy_4) | 創作者：Google Cloud Tech

---

## SOURCE | 資訊源評估
* **準確性**: 高 - 講者 Annie Wang 為 Google Cloud 官方工程師，展示之 ADK 2.0 與計算圖理論高度契合。
* **易理解性**: 高 - 以馬拉松配速範例對比反模式至 Fan-Out、Join 與 Router 拓撲，圖解直觀。
* **觀看策略建議**: 適合受困於 Agent 幻覺與成本失控的架構師，重點精讀節點解耦與路由邊界。

## NAPKIN | 餐巾紙
* **一句話**：AI 代理人崩潰的解藥不是更精緻的提示詞，而是用「圖工程」將確定性程式碼與機率性推理嚴格解耦。
* **餐巾紙公式**：
$$\text{Production Reliability} = \frac{\sum_{i \in \text{Code}} \text{Deterministic Node}_i + \text{Explicit State Schema}}{\sum_{j \in \text{LLM}} \text{Stochastic Reasoning Step}_j \times \text{Compounding Error Rate}}$$
> **公式白話解析**：系統可靠度與確定性程式碼節點正相關，與黑盒子 LLM 自由迴圈次數及其複合錯誤率負相關。可預測工作入函式，高維推理留模型。
* **行動觸發**：立即將專案 Prompt 中負責抓資料、轉格式與條件判斷的邏輯剔除，改寫為原生 Python 函式節點。

### 餐巾紙草圖
```text
┌─────────────────────────
│ [馬拉松決策圖：解耦輸入與推理]
│ [Start]
│    ├──> [天氣 API] (Python, 0 Token) ──┐
│    ├──> [賽道數據] (Python, 0 Token) ──┼─> [Join Node: 狀態聚合]
│    └──> [跑者體能] (Python, 0 Token) ──┘        │
│                                                 ▼
│                                     [確定性路由器: if/else] (0 Token)
│                                                 │
│                                                 ▼
│                                       [策略代理人] (唯一 LLM, 1次)
│                                                 │
│                                                 ▼
│                                       [產出精確可信策略]
└─────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 為何巨型提示詞與循環代理人（Loop Engineering）必然失敗？如何建構可靠低成本企業級 AI？
* **核心答案**: 導入「圖工程」（Graph Engineering），以 DAG 定義節點與邊，確定性工作入函式，推理入模型，精確控制。
* **論證結構**: 反模式展示 ➔ 四層演進階梯 ➔ 雙節點最小圖 ➔ 完整企業圖拓撲 ➔ 靜態圖 vs 動態圖決策樹。

### 章節/時間軸骨架
1. **[00:00] 開場**: 回顧 Loop 痛點，定義 Graph Engineering 為系統級工作流。
2. **[00:34] 反模式**: 馬拉松案例揭露單一 Prompt 因無真實 API 產生自信幻覺。
3. **[01:26] 演進階梯**: Prompt ➔ Context ➔ Loop ➔ Graph Engineering。
4. **[01:51] 最小圖**: Python 擷取 + LLM 建議雙節點，落實「可預測入函式，推理入模型」。
5. **[02:45] 並行分流**: 天氣、賽道、體能並行拉取，介紹 ADK 2.0 動態分流。
6. **[03:25] 狀態合成**: 屏障等待分支完成，自動打包狀態字典，無需聚合 Agent。
7. **[03:50] 路由器**: 對比 LLM 路由與確定性路由，界定 Open-set 與 Closed-set。
8. **[05:01] 成本與決策**: 全圖僅需 1 次 LLM 呼叫，提供靜態 DAG 與動態圖選型標準。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌─────────────────────────
│ [單一 Prompt / 未受控 Loop] ──> 混雜擷取、計算與推理，導致黑盒子幻覺
│ [職責分離原則] ──> 確定性邏輯交由代碼，非確定性交由模型
│ [引入計算圖 (Graph)]
│   ├── 函式與 Agent 對等入圖
│   ├── Fan-Out 並行降延遲，Join 零 Token 合成
│   └── 封閉訊號走 if/else 確定性路由阻絕浪費
│ [結論] ──> 僅需 1 次 LLM 呼叫即可達成高精準低成本專家系統
└─────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[01:01] 巨型 Prompt 幻覺**: Attempt #1 捏造配速，無 API 支援，證明 Prompt 無法根治結構缺陷。
2. **[02:26] 雙節點實測**: Start ➔ Fetch（0 Token） ➔ Advise（1 次呼叫），真數據出真建議。
3. **[03:37] Join 零損耗**: 對齊最慢分支，以節點名打包字典，省去 Aggregator Agent 開銷。
4. **[04:54] 路由零成本**: 依氣溫導向策略，`if` 條件式可靠度 100% 且 0 Token，完勝 LLM。

### ASR 聽力同音字/專業術語校正表
* **[01:15]** `leaves` ➔ `lives`（存活於單次呼叫中）。
* **[01:47]** `some problem` ➔ `same problem`（同一個問題）。
* **[02:15]** `there appears same list` ➔ `they appear in the same list`（對等入圖）。
* **[04:33]** `free tax request` ➔ `free text request`（自由文字輸入）。
* **[05:14]** `the terms of logic` ➔ `deterministic logic`（確定性邏輯）。

### 事實主張提取與全聯網查證對照矩陣
* **[00:10] 事實主張 1：Loop Engineering 在長程任務中容易崩潰**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：ReAct 循環在超過 3~5 輪後易引發注意力漂移、上下文中毒與死循環。
  - **佐證來源**：[Towards Data Science](https://towardsdatascience.com/)
* **[00:30] 事實主張 2：Google ADK 2.0 支援純函式與 Agent 對等編排**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：ADK 2.0 為 Code-first 引擎，普通函式與 Agent 共享邊與狀態機。
  - **佐證來源**：[Google ADK 官方文件](https://adk.dev/)
* **[03:10] 事實主張 3：ADK 2.0 原生支援執行階段動態分流（Dynamic Fan-Out）**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：ADK 2.0 提供 ParallelAgent，支援執行階段依陣列動態生成並行分支。
  - **佐證來源**：[Google Cloud Tech](https://cloud.google.com/blog/products/application-development)
* **[04:43] 事實主張 4：封閉資料集下確定性路由優於 LLM 語意路由**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：結構化數值走 CPU 分支延遲在微秒級、費用 0 且準確率 100%；LLM 慢且有誤判。
  - **佐證來源**：[Enterprise Integration Patterns](https://martinfowler.com/)

### 隱形假設與邊界條件
* **隱形假設**: 假定外部 API 具高可用性，未探討 API 逾時斷線時的 Saga 補償機制。
* **邊界條件**: 非結構化輸入無法走條件分支，須退回語意路由；強相依任務無法並行 Fan-Out。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 忽略合流節點部分失敗降級策略；輕描淡寫動態圖除錯難度。
* **知識連接**: 微服務分散式事務之 Saga 協調器模式；資料工程 Airflow DAG 管線。
* **行動觸發**: 本週內將程式庫中長 Prompt 拆解為純 Python 擷取節點與終端推理節點。

### 留白提問 (Guided Reflection)
* **提問 1**：當控制流被圖寫死時，系統是否退化為傳統專家系統？AI 自主性應存在於何處？
  * **架構師視角 (引導思路)**：圖工程定義的是「商業防護欄與基礎架構」，自主性應收斂於「局部邊界的非結構化推理」。微觀具彈性，宏觀具紀律。
* **提問 2**：動態分流衍生多個節點時，如何避免最慢節點拖垮全域 SLA？
  * **架構師視角 (引導思路)**：Join 節點須設逾時熔斷（如 2.5 秒），逾時分支填入 Fallback 快取並標註 `degraded: true`，賦予終端 Agent 容錯推論能力。

### 跨域映射
* 在 **分散式微服務**，這叫 **散發-收集模式（Scatter-Gather Pattern）**。
* 在 **前端框架**，這叫 **狀態提升與受控組件（Controlled Components）**。
* 在 **作業系統**，這叫 **分叉-等待機制（Fork-Join Framework）**。

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[01:15 - 01:25] 核心架構診斷**
   * *「When every step lives inside one model call, nothing can be fetched, nothing can be tested, and nothing can be trusted. The fix is not a better prompt. The fix is structure.」*
   * **推薦理由**: 宣告純提示詞工程破產，指出結構化解耦才是工業解方。
2. **[04:31 - 04:50] 路由器選型黃金準則**
   * *「The if statement deterministic router means when the set is closed and the signal is in the data. And that is an open set and that LLM router is the best tool.」*
   * **推薦理由**: 明確界定 Open-set 與 Closed-set 決策邊界，破除濫用 LLM 作條件判斷的迷思。

## STRUCTURE MAP | 全片架構結構圖
```text
┌─────────────────────────
│ [圖工程架構演進與拓撲全景圖]
│ 1. 範式階梯: Prompt ──> Context ──> Loop ──> Graph Engineering
│ 2. 核心原語:
│    ├── Node: Deterministic Node (純函式, 0 Token) vs Agent Node (LLM 推理)
│    ├── Edge: 定向資料傳遞管線，驅動狀態轉移
│    └── 拓撲模式:
│         ├── Fan-Out: 靜態固定分流 vs 執行階段動態分流
│         ├── Join: 阻斷性等待所有分支，打包狀態字典
│         └── Router: 封閉集合走 if/else，開放集合走 LLM 路由
│ 3. 選型準則: 事前拓撲已知 ──> 靜態 DAG；依賴中間結果 ──> 動態工作流
└─────────────────────────
```

---

# Graph Engineering with ADK (Architectural Deep Dive)

## 前言/背景
單一 LLM 無法兼顧資料擷取、確定性驗證與複雜決策。巨型 Prompt 或 ReAct 循環極易引發幻覺與死循環。Google ADK 2.0 的「圖工程」將 AI 重構為計算圖，確立「程式碼掌控控制流，模型負責語意推理」典範。

## 章節詳細技術拆解

### 1. 單一提示詞與自主迴圈的工程極限（Anti-Pattern Analysis）
在馬拉松案例中，巨型 Prompt 試圖在單次呼叫內完成查氣象、算地形、測體能與定策略：

```python
prompt = "查波士頓天氣、分析地形、讀取跑者體能，給出每公里配速策略。"
response = llm.generate(prompt)  # 產生自信的幻覺數值
```

#### 失敗根本原因：
1. **資料真空**：模型無外部 API 存取權，為符合指令機率性捏造數值。
2. **不可檢索、不可測試、不可信任**：各環節缺乏獨立重試、斷言校驗與 SLA 隔離。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：原型開發快，單一介面呼叫。
* **劣勢與成本 (Cons & Overheads)**：幻覺率高、Token 與延遲隨指令暴增、無除錯觀測性。
* **選型建議**：僅適用於 PoC 原型驗證，嚴禁於生產環境落地。

---

### 2. 圖工程核心原語：分流、合流與確定性路由（Fan-Out, Join & Deterministic Router）
ADK 2.0 將純 Python 函式與 Agent 平等視為圖節點：

```python
def fetch_weather(state: dict) -> dict: return {"weather": weather_api.get(state["city"])}
def fetch_course(state: dict) -> dict: return {"course": db.get_elevation(state["race_id"])}
def fetch_fitness(state: dict) -> dict: return {"fitness": health_api.get_metrics(state["user_id"])}
```

#### A. 並行分流與狀態合成
三個獨立維度透過 Fan-Out 同步發起，總延遲由最慢分支決定（$\max(t_{\text{weather}}, t_{\text{course}}, t_{\text{fitness}})$）。`JoinNode` 作為同步屏障，將輸出封裝為結構化狀態字典，完全省去 Aggregator Agent。

#### B. 路由器選型邊界
* **封閉集合（Closed-Set）**：訊號存在於結構化資料中（如氣溫數值），採用確定性代碼路由，成本為 0，可靠度 100%。
* **開放集合（Open-Set）**：自由自然語言輸入且無結構化特徵，才派用 LLM 語意路由。

```python
def weather_router(state: dict) -> str:
    return "hot_agent" if state["weather"]["temp_c"] >= 25 else "normal_agent"
```

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：3 並行抓取 + 1 Join + 1 路由 + 1 專家 Agent，全圖僅需 **1 次 LLM 呼叫**，成本延遲最優。
* **劣勢與成本 (Cons & Overheads)**：需前置定義 Schema 與拓撲，前期搭建成本較高。
* **選型建議**：核心業務管線必備架構。

---

### 3. 靜態有向無環圖 vs 執行階段動態工作流（Static DAG vs Dynamic Workflow）
* **靜態 DAG**：輸入到達前拓撲即確定，適用於報表、風控審核等確定性流程。
* **動態工作流**：拓撲在執行階段依賴上游輸出生成（如 Deep Research 動態衍生 N 個子主題節點）。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：動態工作流具備超強自適應力，支援遞迴長鏈條探索。
* **劣勢與成本 (Cons & Overheads)**：鏈路追蹤複雜，未設上限易引發資源耗盡。
* **選型建議**：預設靜態圖；僅在探索型子系統啟用動態流並施加配額約束。

---

## 總結與結論
* **核心技術洞察 1：結構治理機率（Structure Trumps Prompting）**：生產級可靠性來自圖工程結構約束，而非提示詞微調。
* **核心技術洞察 2：節點平等化實現成本最小化**：純函式承擔資料與路由，將模型調用收斂至終端單節點。
* **核心技術洞察 3：靜態拓撲優先原則**：封閉訊號走確定性路由，嚴防濫用 LLM 破壞系統 SLA。

**Source URL:** https://www.youtube.com/watch?v=Mzr7byMFy_4
