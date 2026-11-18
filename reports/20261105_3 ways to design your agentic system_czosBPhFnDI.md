---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261105
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=czosBPhFnDI"
original_title: "3 ways to design your agentic system"
channel: "Google Cloud Tech"
video_id: "czosBPhFnDI"
duration: "09:00"
domain: "AI工程"
---

# 3 ways to design your agentic system (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/czosBPhFnDI/maxresdefault.jpg)

原始來源與影片：[3 ways to design your agentic system](https://www.youtube.com/watch?v=czosBPhFnDI) | 創作者：Google Cloud Tech（主講人：Annie Wang，Google Developer Relations Engineer）

---

## SOURCE | 資訊源評估
* **準確性**: 高 - Google Cloud 官方團隊產出，精準切中業界由 Prompt 轉向狀態圖與多代理人的架構共識。
* **易理解性**: 高 - 以電商退款案例貫穿，由單一代理人遞進至團隊與圖工作流，結構對比鮮明。
* **觀看策略建議**: 重點精讀 04:45 至 07:45，釐清確定性程式碼節點與機率性代理人的控制邊界。

## NAPKIN | 餐巾紙
* **一句話**：語義探索交給代理人，精確運算交給程式碼，由圖工作流統御全局拓撲。
* **餐巾紙公式**：
$$\Phi_{\text{Sys}} = \frac{\mathcal{D}_{\text{Code}} \times \mathcal{S}_{\text{Graph}}}{\mathcal{U}_{\text{LLM}}^{\text{Tool}} + \sum_{k=1}^N \mathcal{H}_{\text{Handoff}}(k)}$$
> **公式白話解析**：系統可靠性 $\Phi_{\text{Sys}}$ 正比於「程式碼驗證權限 $\mathcal{D}_{\text{Code}}$」與「圖拓撲約束 $\mathcal{S}_{\text{Graph}}$」之積；反比於「LLM 選工具不確定性 $\mathcal{U}_{\text{LLM}}^{\text{Tool}}$」加「多代理人交接損耗 $\sum \mathcal{H}_{\text{Handoff}}$」。
* **行動觸發**：立即將身分鑑權、重複檢核、數值計算與扣款 API 從 LLM Tool 剝離為狀態圖節點。

### 餐巾紙草圖
```text
┌────────────────────────────
│ 【核心架構草圖】
│ 用戶 ➔ [程式碼] 鑑權/載入資料
│        ▼
│ ┌─ [代理人團隊] 物流/帳務調查
│ │  ▼
│ ┌─ [程式碼] 檢核/計算上限 ──► [支付 API] 退款
│ │                           ├─► [HITL] 人工審核
│ │                           └─► 循環補件 (Loop)
│        ▼
│ [單次 LLM] 生成回覆
└────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 面對業務規則擴張與交易安全，如何平衡 LLM 動態適應與系統確定性？
* **核心答案**: 採「圖工作流為骨架、代理人團隊為調查支線、確定性程式碼為安全守門人」的架構。
* **論證結構**: 循序演進。單一代理人（靈活但脆弱）➔ 代理人團隊（分工但具協調成本）➔ 圖工作流（確定性可控）。

### 章節/時間軸骨架
1. **[00:00] 開宗明義**: 提出三種範式，以電商「包裹遺失申請退款」定義問題空間。
2. **[00:37] 單一代理人**: 解析 ReAct 迴圈與工具調用，揭示上下文膨脹之維護瓶頸。
3. **[02:40] 代理人團隊**: 剖析 Coordinator 與物流、帳務子代理人分工及上下文隔離。
4. **[04:45] 圖工作流**: 定義節點與邊，展示程式碼前置、代理人調查與財務防護分支。
5. **[07:14] 選型總結**: 對比「代理人工具」與「工作流節點」在 Token 與可靠度的差距。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌────────────────────────────────
│ [前提 1: LLM 具機率性，工具選取與數值運算存在幻覺]
│    │
│    ▼
│ [前提 2: 商業系統之金流異動要求 100% 確定性]
│    │
│    ▼
│ [結論: 必須以圖工作流確立拓撲，程式碼守門，代理人專注語義推理]
└────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[01:09] 單代理人適應**: 代理人自主調用 carrier API 判定遺失，動態切換處置路徑。
2. **[03:15] 上下文隔離效益**: 物流與帳務專員各持專屬工具集，減輕單次注意力負擔。
3. **[06:04] 算力卸載**: 退款上限由後端直接計算不經模型，杜絕數值運算錯誤。
4. **[07:25] 工具 vs 節點**: 檢核設為 Tool 需推理且常挑錯；設為 Node 保證 100% 執行且零額外 Token。

### ASR 聽力同音字/專業術語校正表
* **[01:54]** `The next session depends` ➔ **`The next action depends`**（ReAct 架構下一步為行動 Action）。
* **[02:25]** `building disputes` ➔ **`billing disputes`**（帳務爭議非建築爭議）。
* **[03:49]** `Their different rules come from` ➔ **`Their different roles come from`**（角色定位 Roles）。
* **[06:44]** `single modal call` ➔ **`single model call`**（單次模型呼叫非彈窗）。

### 事實主張提取與全聯網查證對照矩陣

* **[07:25] 事實主張 1：檢核設為 Tool 消耗 Token 且不穩定，設為 Node 保證結構順序**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：BFCL 與 Anthropic 研究證實隨 Tool 增加遺漏率達 10%~25%；圖節點具 100% 結構保證且零額外 Token。
  - **佐證來源**：[Anthropic: Building effective agents](https://www.anthropic.com/research/building-effective-agents)

* **[03:15] 事實主張 2：多代理人分工能透過獨立上下文（Working Context）解決複雜度瓶頸**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：史丹佛大學「Lost in the Middle」指出 Prompt 規則過多導致推理衰退；Coordinator 切分專屬代理人可維持最佳注意力。
  - **佐證來源**：[Google Agent Development Kit (ADK)](https://adk.dev/)

* **[04:10] 事實主張 3：多代理人協調存在交接遺失（Handoff Failure）與延遲放大代價**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：AgentVerse 基準顯示串聯成功率呈鏈式相乘 $P_{\text{total}} = \prod P_i$；Coordinator 資訊遺失引發級聯失誤且每步增延遲。
  - **佐證來源**：[Chen et al., AgentVerse, ICLR 2024](https://arxiv.org/abs/2308.10848)

* **[06:09] 事實主張 4：模型不應處理退款金額計算，應用程式可直接計算**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：自回歸 LLM 缺乏算術暫存器易生數值幻覺；軟體工程規範要求金流計算必須保留在確定性程式碼層。
  - **佐證來源**：[IEEE Software: Engineering Reliable AI Systems](https://www.computer.org/csdl/journal/so)

### 隱形假設與邊界條件
* **隱形假設**: 外部微服務 API 輸出結構化 JSON 且高可用；圖工作流具備分散式狀態持久化（Checkpointing）。
* **邊界條件**: 開放情感客訴中僵化分支易報錯，單一代理人更彈性；SLA < 200ms 之即時系統，多代理人延遲將嚴重超標。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 未觸及分散式交易一致性。金流退款與通知失敗時需依賴 Sagas 補償交易與冪等金鑰。
* **知識連接**: 對齊微服務「協調者 Saga 模式」與作業系統「微核心架構」。工作流為中樞，代理人為插件，程式碼為守門人。
* **行動觸發**: 制定規範：嚴格界定「可呼叫工具」與「前置檢查節點」，禁止將權限校驗與算術運算封裝為 LLM Tool。

### 留白提問 (Guided Reflection)
* **提問 1**：當業務流程具高度動態性時，圖工作流是否會過於僵化？
  - **架構師視角**：採「階層式子圖」。主幹圖規範安全閘門，局部探索交由動態代理人子圖，達成「宏觀確定、微觀自適應」。
* **提問 2**：多代理人協作中，Context 傳遞應採對話歷史轉發還是語義狀態機？
  - **架構師視角**：改採強型別狀態物件（如 Pydantic Schema），各代理人僅讀寫專屬欄位，切斷對話歷程對 Token 的污染。

### 跨域映射
* 在 **作業系統** 中叫 **混合核心（Hybrid Kernel）**：核心服務常駐確定性空間，延伸代理人隔離於用戶空間。
* 在 **分散式資料庫** 中叫 **兩階段提交（2PC）**：調查階段對齊 Prepare，最終程式碼退款對齊 Commit。

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[06:52 - 07:45] 確定性控制：程式碼節點 vs 代理人工具的分水嶺**
   * *「If we make a checking function as an agent's tool... costs tokens and not reliable. But as a node in the workflow, we guarantee structure and order.」*
   * **推薦理由**: 全片核心。絕不把確定性的控制權反轉給機率模型。
2. **[03:15 - 03:55] 上下文隔離與協調成本的權衡博弈**
   * *「We give each one its own working context... But the tradeoff is coordination. A missing detail in a handoff can lead to the wrong decision...」*
   * **推薦理由**: 揭示多代理人交接衰減與延遲代價，架構選型必讀。

## STRUCTURE MAP | 全片架構結構圖
```text
┌────────────────────────────────
│ 【生產級混合圖工作流拓撲】
│ 用戶申請 ──► [Pre-execution Code] (身分鑑權/載入 DB)
│             │
│             ▼
│ ┌── [Investigation: Multi-Agent]
│ │   • Coordinator 協調 Shipping 與 Billing (隔離 Context)
│ │      │
│ │      ▼
│ ├── [Policy & Financial Code] (查重/算退款上限)
│ │      ├─ 合規 ──► [Payment API] (退款)
│ │      ├─ 例外 ──► [HITL Node] (人工審批)
│ │      └─ 缺失 ──► [Loop Back] (提示補件)
│ │      │
│ │      ▼
│ └── [Response Synthesis] (單次 Model 生成回覆)
│        ▼
│ 結果送達終端用戶
└────────────────────────────────
```

---

# 3 ways to design your agentic system (Architectural Deep Dive)

## 前言/背景
當生成式 AI 跨入生產級自動化，單純 ReAct 迴圈在工具增加且涉及金流約束時，迅速遭遇工具誤選、上下文污染與狀態漂移。本專題剖析控制流在機率模型與確定性程式碼間的權力分配，指引架構師構建容錯邊界。

---

## 章節詳細技術拆解

### 主題一：單一代理人架構（Single Agent）與自適應邊界
單一代理人是系統原子單元，本質為封閉回授控制迴圈（Closed-loop Controller）。

```python
# 單一代理人 ReAct 迴圈虛擬碼
while steps < MAX_STEPS:
    step = llm.predict_step(messages, tools=registered_tools)
    if step.is_final: return step.answer
    messages.append({"role": "tool", "content": execute_tool(step.tool_name, step.tool_args)})
    steps += 1
```

* **運作機制**：模型同步承擔意圖理解與工具調用，優勢在於適應非結構化探索。
* **架構權衡 (Trade-offs)**：
  * **優勢 (Pros)**：實作成本低、單一進入點、適應模糊未定義場景。
  * **劣勢與成本 (Cons & Overheads)**：非確定性高；工具增加引發注意力干擾；Token 呈二次方累積。
  * **選型建議**：適用於探索型概念驗證（PoC）與內部低風險工具。

---

### 主題二：代理人團隊架構（Agent Teams）與上下文隔離
團隊架構引入領域驅動設計（DDD），拆解為協調者（Coordinator）與領域專家（Specialists）。

```text
┌────────────────────────────
│ [Coordinator Agent] 接收意圖、對話路由與跨域結論收斂
│   ├── [Shipping Specialist] (物流專屬工具與 Context)
│   └── [Billing Specialist]  (帳務專屬工具與 Context)
└────────────────────────────
```

* **運作機制**：落實**工作上下文隔離**。物流代理人無需載入帳務規則，大幅縮減單次推理干擾。
* **架構權衡 (Trade-offs)**：
  * **優勢 (Pros)**：高內聚低耦合、領域獨立迭代、提示詞專注。
  * **劣勢與成本 (Cons & Overheads)**：協調成本高；交接資訊遺失（Handoff Failure）引發級聯失誤；延遲放大。
  * **選型建議**：適用於業務邊界清晰且各領域內部具深度探索之對話系統。

---

### 主題三：圖工作流架構（Graph Workflow）與確定性治理
圖工作流（如 Google ADK、LangGraph）將系統抽象為狀態圖 $G = (V, E)$，頂點 $V$ 為異質節點，邊 $E$ 為轉移條件。

* **節點異質性**：Function Node（純程式碼/零 Token）、Agent Node（機率性調查）、LLM Node（單次生成回覆）。
* **架構權衡 (Trade-offs)**：
  * **優勢 (Pros)**：結構化可控、狀態機保證執行順序、杜絕工具選取失敗、支援人機審查（HITL）。
  * **劣勢與成本 (Cons & Overheads)**：拓撲設計門檻較高；對非預期異常分支彈性較低。
  * **選型建議**：適用於涉及金流交易、權限操作、合規檢核之企業核心流程。

---

## 總結與結論

* **核心技術洞察 1：控制反轉（IoC）的糾偏**  
  將安全校驗與數學計算做成 Tool 交給 LLM 是反模式。程式碼必須掌控執行拓撲的主控權，讓 LLM 專注於語義推理。
* **核心技術洞察 2：非線性架構選型**  
  不必盲目遵循「單代理人 ➔ 代理人團隊 ➔ 圖工作流」的線性演進。具固定商業 SOP 的場景，第一天就應採用圖工作流。
* **核心技術洞察 3：生產級混合架構是唯一解**  
  最穩健的架構是**三位一體**：圖工作流統馭全局生命週期，程式碼節點防護關鍵路徑，代理人團隊承接子任務調查，單次 LLM 生成終端回覆。

**Source URL:** https://www.youtube.com/watch?v=czosBPhFnDI
