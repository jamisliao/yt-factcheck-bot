---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261125
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=aoOg28r6ORI"
original_title: "备受争议的 T3 Code 如何一套 UI 接入多个 Coding Agent？"
channel: "01Coder"
video_id: "aoOg28r6ORI"
duration: "未知長度"
domain: "AI工程"
---

# 备受争议的 T3 Code 如何一套 UI 接入多个 Coding Agent？ (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/aoOg28r6ORI/maxresdefault.jpg)

原始來源與影片：[备受争议的 T3 Code 如何一套 UI 接入多个 Coding Agent？](https://www.youtube.com/watch?v=aoOg28r6ORI) | 創作者：01Coder

---

## SOURCE | 資訊源評估
* **準確性**: 高 - 對照 `pingdotgg/t3code` 原始碼與執行期介面拆解，技術脈絡皆屬實；唯刻意略過遙測爭議並淡化訂閱條款風險。
* **易理解性**: 中 - 直接切入 JSON-RPC 與事件溯源管線，適合具備 Agent 開發經驗的工程師。
* **觀看策略建議**: 精讀 [02:02]-[11:20] 架構段並對照 `pingdotgg/t3code`，同時補讀 Anthropic OAuth 合規文件。

## NAPKIN | 餐巾紙
* **一句話**：T3 Code 分離「控制面與執行面」，透過三路適配器（`app-server`/SDK/ACP）與事件溯源管線，將異質 Coding Agent 統一於單一 UI。
* **餐巾紙公式**：
$$\text{Control Plane} = \text{EventSourced}(\text{Orchestrator} \to \text{EventSink} \to \text{EffectWorker}) \times \sum_{i} \text{Adapter}_i(\text{Harness}_i) + \text{PortableHandoff}$$
> **公式白話解析**：輸入為跨端任務與原生執行期；權衡在於複用原廠工具迴圈不重造輪子，但需承擔多協定適配成本；輸出為支援遠端審批與跨 Agent 接力的統一操控面。
* **行動觸發**：建置多 Agent 平台時，優先實作「交易寫入狀態 + Worker 非同步驅動」與 ACP V2 適配層，而非直連單一模型 API。

### 餐巾紙草圖
```text
┌───────────────────────────────────────────────────
│ Clients (Web / Desktop / Mobile) <-- App-Layer RPC
│               │
│ T3 Server: Orchestrator ─▶ EventSink (Tx) ─▶ EffectWorker
│                                                  │
│   ┌──────────────┬──────────────┬────────────────┴
│   ▼              ▼              ▼
│ Codex          Claude         Antigravity / Registry
│ (app-server)   (Agent SDK)    (ACP V1/V2 over stdio)
└───────────────────────────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 如何在不重造模型推理與工具迴圈的前提下，用一套 UI 調度 Codex、Claude Code 與 Antigravity？
* **核心答案**: T3 Code 作為控制面，經 `app-server`、Agent SDK 與 ACP 驅動底層執行期，並以事件溯源與 Portable Handoff 統一狀態與交接。
* **論證結構**: 功能演示 ➔ 雙層架構 ➔ 三路介面 ➔ 請求事件流 ➔ ACP 深潛 ➔ 上下文交接。

### 章節/時間軸骨架
1. **[00:04] 背景定調**: 避開社群爭議，聚焦多 Agent 接入邊界。
2. **[01:17] 雙層架構**: 區分 T3 控制面與底層原生執行期。
3. **[02:02] 三路接入**: 解析 Codex `app-server`、Claude Agent SDK 與 Antigravity ACP。
4. **[04:25] 請求鏈路**: 以計價修復追蹤 `Orchestrator → EventSink → EffectWorker → Adapter`。
5. **[06:26] ACP 協定**: 剖析 JSON-RPC 生命週期、V1/V2 完成信號與能力覆寫。
6. **[10:27] 交接與合規**: 說明 Portable Handoff 與廠商訂閱核對。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌─────────────────────────────────────────────────────
│ 1. 複用原生 Harness（模型與工具迴圈）避免重造輪子
│      │
│      ▼
│ 2. 三路適配（app-server / SDK / ACP）+ 注入 T3 MCP
│      │
│      ▼
│ 3. EventSink 交易寫入解耦狀態決策與 EffectWorker 執行
│      │
│      ▼
│ 4. Adapter 事件歸一化 + Portable Handoff 統一 UI
└─────────────────────────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[02:08] 三大介面**: Codex 用 `thread/start` 與 `turn/start`；Claude 用 SDK `query()` 搭 `claude_code` Preset；Antigravity 走 ACP 搭覆寫邏輯。
2. **[04:50] 計價修復**: 送出後先寫入交易顯示「已接受」，再由 Worker 驅動 Codex 跑測試、修正邏輯並於並排 Diff 呈現修改。
3. **[08:57] ACP V1/V2**: V1 由 `session/prompt` 回應帶停止原因；V2 立即回傳接受回應，再以空閒狀態更新宣告前台結束。

### ASR 聽力同音字/專業術語校正表
* **[02:16] 誤識**：`thread start` / `turn start` ➔ **更正**：`thread/start` / `turn/start`（Codex `app-server`）。
* **[07:52] 誤識**：`session new` / `prompt` / `update` ➔ **更正**：`session/new` / `session/prompt` / `session/update`。
* **[08:43] 誤識**：`session request permission` ➔ **更正**：`session/request_permission`。
* **[10:03] 誤識**：`Overwrite` / `Registry Agent` ➔ **更正**：`Override`（覆寫）與 `ACP Registry Agent`。

### 事實主張提取與全聯網查證對照矩陣
* **[00:07] 主張 1：T3 Code 引發社群爭議，但實現一套 UI 接入多款 Agent。**
  - **評級**：【✅ 查證屬實】
  - **說明**：`pingdotgg/t3code` 為 MIT 控制面。2026 年 11 月因創辦人斥責中文化分支為「Temu3 Code」引發審計，揭露其自 3 月預設開啟 PostHog 遙測、讀取本機設定雜湊，且 6 月曾刪除「Zero telemetry」宣稱；團隊隨後移除爭議遙測並補上 `DO_NOT_TRACK` 與商標條款。
  - **來源**：[GitHub - pingdotgg/t3code](https://github.com/pingdotgg/t3code)
* **[02:10] 主張 2：Codex 透過 `app-server` 的 `thread/start` 與 `turn/start` 通訊。**
  - **評級**：【✅ 查證屬實】
  - **說明**：`openai/codex` 內 `codex-rs/app-server` 透過 `stdio`/WebSocket 提供 JSON-RPC，依 `initialize` ➔ `thread/start` ➔ `turn/start` 運作並支援 *Sign in with ChatGPT*。
  - **來源**：[GitHub - openai/codex](https://github.com/openai/codex)
* **[02:25] 主張 3：Claude 使用 Agent SDK `query` 與 `claude_code` Preset，亦可走 `claude-agent-acp`。**
  - **評級**：【✅ 查證屬實】
  - **說明**：`@anthropic-ai/claude-agent-sdk` 提供 `query()` 與 `preset: "claude_code"`；`@agentclientprotocol/claude-agent-acp` 將其封裝為 ACP，T3 支援 `CLAUDE_AGENT_ACP_EXPERIMENTAL_V2=0` 回退 V1。
  - **來源**：[GitHub - pingdotgg/t3code](https://github.com/pingdotgg/t3code)
* **[05:15] 主張 4：`Orchestrator → EventSink → EffectWorker` 分離狀態與外部工作。**
  - **評級**：【✅ 查證屬實】
  - **說明**：對應 `apps/server/src/orchestration-v2/`，採 Effect-TS 與 SQLite 交易持久化事件、投影與副作用佇列，再由 Worker 驅動 Provider。
  - **來源**：[GitHub - pingdotgg/t3code](https://github.com/pingdotgg/t3code)
* **[06:28] 主張 5：ACP 類似 LSP，V1 與 V2 預覽版的 `session/prompt` 完成信號不同。**
  - **評級**：【✅ 查證屬實】
  - **說明**：Zed 與 JetBrains 主導的 ACP 於 V2 改採「立即 Ack + `state_update`/空閒更新結束回合」，避免阻塞單一 RPC。
  - **來源**：[Agent Client Protocol](https://agentclientprotocol.com)
* **[03:02] 主張 6：可複用各廠牌訂閱登入，僅需核對廠商範圍。**
  - **評級**：【⚠️ 部分不符 / 缺乏脈絡】
  - **說明**：Anthropic 明文禁止將 Free/Pro/Max OAuth Token 用於任何第三方工具（**含 Agent SDK**），違規將回傳 `403 permission_error` 或封號，SDK 必須使用 API Key；Google 亦區分互動式 `agy acp` 與自動化迴圈。
  - **來源**：[Claude Code Legal and Compliance](https://code.claude.com/docs/en/legal-and-compliance)

### 隱形假設與邊界條件
* **隱形假設**: T3 Server 與 Git 工作區、本地 CLI 位於同一主機；跨端依賴應用層 RPC。
* **邊界條件**: 自動化迴圈若走消費級 OAuth 極易觸發封鎖；長對話切換受限 Token 預算裁剪，可能遺失部分工具脈絡。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 避談爭議掩蓋了「高權限本地控制面的隱私契約」，亦低估了 Claude Agent SDK 禁用訂閱憑證的商業限制。
* **知識連接**: 與 **LSP** 及 **Outbox Pattern** 同構；相較極簡的 **Pi Coding Agent**（[pi.dev](https://pi.dev)，四工具自控迴圈），T3 選擇「厚控制面 + 複用原廠執行期」。
* **行動觸發**: 盤點團隊 AI 憑證邊界，嚴格隔離「互動式本機 CLI」與「API Key 自動化管線」。

### 留白提問 (Guided Reflection)
* **提問 1**：多 Agent 控制面如何在「保留原廠 Harness 優勢」與「跨 Agent 無損交接」間取得平衡？
  * **架構師視角 (引導思路)**：避免 100% 轉譯異質 Tool Call，改以「使用者意圖 + 關鍵命令輸出 + Git Diff」作為通用 IR，保留底層迴圈自治權。
* **提問 2**：擁有本地全盤存取權的開源 Agent UI，如何建立可驗證的隱私邊界？
  * **架構師視角 (引導思路)**：遙測預設關閉（Opt-in）且支援 `DO_NOT_TRACK`，對外請求集中於可審計 Egress 模組，並切割程式碼授權與商標規範。

### 跨域映射
* 在 **編輯器工程**，這叫 **LSP / DAP**
* 在 **微服務系統**，這叫 **Transactional Outbox Pattern**

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[05:15] 狀態與外部執行的交易解耦**
   * *「T3 把決定狀態和執行外部工作分開了……等事務提交，EffectWorker 再調用底層的智慧體。」*
   * **推薦理由**: 點出跨裝置同步與斷線可恢復性的核心資料流。
2. **[08:57] ACP V1 與 V2 的回合結束語意**
   * *「第二版預覽版先返回接受響應，繼續報告進度，最後透過空閒狀態更新報告前台結束。」*
   * **推薦理由**: 捕捉 Agent 協定從同步阻塞走向非同步狀態機的關鍵演進。

## STRUCTURE MAP | 全片架構結構圖
```text
┌─────────────────────────────────────────────────────────
│ [Clients] Web / Desktop / Mobile  <── App RPC / Diff
│                 │
│ [T3 Server Host]
│   ├── Orchestrator ─▶ EventSink (SQLite Tx) ─▶ EffectWorker
│   ├── Portable Handoff (裁切歷史與增量補交)
│   ├── T3 MCP Server (會話管理與任務委派工具)
│   └── Adapter Layer (事件與權限歸一化)
│         ├── Codex app-server (stdio/WS JSON-RPC)
│         ├── Claude Agent SDK (query + claude_code preset)
│         └── ACP Runtime V1/V2 (Antigravity / claude-agent-acp)
└─────────────────────────────────────────────────────────
```

---

# 备受争议的 T3 Code 如何一套 UI 接入多个 Coding Agent？ (Architectural Deep Dive)

## 前言/背景
混用 Claude Code、Codex 與 Antigravity 時常受困於視窗碎片化與無法遠端審批。T3 Code 以統一控制平面整合原生 Harness，以下拆解四大核心機制。

## 章節詳細技術拆解

### 1. 三路異質 Agent 接入與 Harness 注入
T3 Code 保留原廠工具迴圈，在指令、MCP 與權限回呼層介入：
* **Codex (`app-server`)**：透過 `codex app-server` 依 `initialize` ➔ `thread/start` ➔ `turn/start` 交換 JSON-RPC，支援 ChatGPT 登入。
* **Claude (`Agent SDK` / `claude-agent-acp`)**：呼叫 `query()`，以 `preset: "claude_code"` 保留原生機制並用 `append` 注入 T3 規則：
```typescript
for await (const msg of query({
  prompt: userPrompt,
  options: {
    systemPrompt: { type: "preset", preset: "claude_code", append: "使用 T3 MCP 委派任務" },
    canUseTool: handleT3ApprovalCallback
  }
})) { /* Adapter 轉為統一事件 */ }
```
* **Antigravity (`ACP Runtime`)**：使用託管 CLI（`agy acp`）並允許專屬覆寫；亦可用 `claude-agent-acp` 掛載 Claude。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：免重寫 Prompt Caching 與沙盒工具，繼承原廠最佳化。
* **劣勢與成本 (Cons & Overheads)**：須維護多套適配器，受制於上游改版與 OAuth 封鎖（Claude SDK 限 API Key）。
* **選型建議**：多模型工作台首選；需極簡自控迴圈則選 Pi Coding Agent。

### 2. 事件溯源與 Transactional Outbox 管線
T3 Server（`orchestration-v2`）採「先落盤、後執行」：`Orchestrator` 判定領域事件後，由 `EventSink` 將事件、投影、回執與待辦操作寫入同一筆 SQLite 交易；提交後 `EffectWorker`（Effect-TS）喚起底層 Agent，再經 `Adapter` 回推前端。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：支援即時受理回執、斷線重連與跨端審批不遺失狀態。
* **劣勢與成本 (Cons & Overheads)**：Effect-TS 與投影版本遷移拉高開發與除錯門檻。
* **選型建議**：多裝置協作與長任務 Human-in-the-loop 必選；單機腳本過度設計。

### 3. ACP V1/V2 協定與能力覆寫
ACP 採 `stdio` JSON-RPC 2.0：經 `initialize` 與 `session/new` 傳入工作目錄與 MCP 設定取得 `sessionId`；`session/prompt` 啟動任務並由 `session/update` 串流輸出，需授權時發起 `session/request_permission`。V1 由回應帶 `stopReason` 結束；V2 預覽版先立即 Ack，再以 `state_update`/空閒更新結束前台，允許背景活動延續。通用 Runtime 預設不宣告檔案/終端能力，由 Provider 透過 Override 決定執行主體。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：一次對接即相容 ACP Registry 生態。
* **劣勢與成本 (Cons & Overheads)**：過渡期須維護 V1/V2 雙狀態機與降級開關（`CLAUDE_AGENT_ACP_EXPERIMENTAL_V2=0`）。
* **選型建議**：新世代 IDE 與控制面板應以 ACP 為標準介面。

### 4. 跨 Agent 上下文交接 (`Portable Handoff`)
同一會話切換 Agent 時，T3 依 Token 預算從持久化紀錄結構化篩選近期對話、命令輸出與 Git Diff 注入新 Agent；舊 Agent 再度接手僅補交離開期間的新增紀錄，並於時間軸標示 `Context handoff pending`。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：確定性裁剪保留錯誤脈絡，切換免手動摘要。
* **劣勢與成本 (Cons & Overheads)**：跨供應商切換必使 Prompt Cache 失效，推升首輪延遲。
* **選型建議**：適合高階模型設計 ➔ 快速模型補測試之接力流程。

## 總結與結論
* **核心洞察 1（控制面與執行面解耦）**：以 `EventSink + EffectWorker` 駕馭原廠 Harness，兼顧跨端審批與工具穩定性。
* **核心洞察 2（協定邁向非同步狀態機）**：ACP V2 將 `session/prompt` 拆為立即 Ack 與事件結束，奠定前後台並行基礎。
* **核心洞察 3（合規與隱私才是生死線）**：高權限控制面須區隔原生 CLI 與 API 憑證，並落實預設零遙測。

**Source URL:** https://www.youtube.com/watch?v=aoOg28r6ORI
