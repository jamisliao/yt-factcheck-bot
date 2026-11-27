---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261124
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=8Aoq6mJeAXI"
original_title: "Lessons from building agents on the Claude Platform"
channel: "Claude"
video_id: "8Aoq6mJeAXI"
duration: "未知長度"
domain: "AI工程"
---

# Lessons from building agents on the Claude Platform (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/8Aoq6mJeAXI/maxresdefault.jpg)

原始來源與影片：[Lessons from building agents on the Claude Platform](https://www.youtube.com/watch?v=8Aoq6mJeAXI) | 創作者：Claude

---

## SOURCE | 資訊源評估
* **準確性**: 高 - 講者為 Anthropic 平台團隊（Jess Yan、Michael Cohen、Lance Martin），論點獲官方文章與實測佐證，唯對託管鎖定著墨較輕。
* **易理解性**: 中 - 含 Harness、Hot Path、Prompt Caching、Cattle vs. Pets 等術語，適合具 LLM 工程經驗者。
* **觀看策略建議**: 先看「餐巾紙草圖」與「架構拆解」，再精聽 `[05:36]`、`[08:58]`、`[12:35]`。

## NAPKIN | 餐巾紙
* **一句話**：解耦「推論大腦（Brain）」、「執行雙手（Hands）」與「事件日誌（Session）」，並以「熱路徑編碼＋離線做夢（Dreaming）」克服記憶腐化與模型迭代僵化。
* **餐巾紙公式**：
$$\text{Agent 可靠度} \propto \frac{\text{介面解耦度 (Brain/Hands/Session)} \times \text{離線整合 (Dreaming)}}{\text{容器狀態耦合度} + \text{過時模型補丁 (Stale Harness)}}$$
> **公式白話解析**：規模化關鍵在無狀態推論、按需沙盒與持久日誌解耦，搭配離線記憶去衝突；容器耦合與舊模型補丁越低，越能無痛承接新模型。
* **行動觸發**：盤點現有 Harness，移除舊模型補丁，將狀態外移至 Append-Only 事件日誌。

### 餐巾紙草圖
```text
┌────────────────────────────────────
│ [Session: Append-Only 事件日誌]
│   ▲ 讀寫脈絡        │ Cron (1~100 份)
│   ▼                 ▼
│ [Brain: 無狀態推論] ──▶ [Dreaming API]
│   │ execute(name,in) │ 產出新記憶版本
│   ▼                  ▼
│ [Hands: 即拋沙盒/MCP] ◀ [Diff 稽核切換]
└────────────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 開發者雖有 Messages API 與 Agent SDK，為何仍難讓 Agent 穩定規模化並長時運行？
* **核心答案**: 以 OS 虛擬化思維重構基礎設施：Brain-Hands-Session 解耦（Cattle not Pets）、動態編排（Flows/Outcomes）與離線做夢（Dreaming）。
* **論證結構**: 內部痛點演進 ＋ 架構對比（Pet vs. Cattle）＋ 客戶與《Pokémon》實證。

### 章節/時間軸骨架
1. **[00:00] 記憶引子**: 以睡眠「做夢」類比熱路徑筆記與離線重整。
2. **[00:22] 三度造輪子**: Anthropic 三次重複建設底座，催生 Managed Agents。
3. **[01:54] Harness 折舊**: 平台抽象沙盒、Skills、安全 MCP 與 Prompt Caching 降維運債。
4. **[04:50] Flows 與 Outcomes**: 執行期動態組裝多代理人與異質模型，對齊獨立驗收。
5. **[08:14] 腦手分離**: 棄單體容器，改採 Checkpoint 與 Cattle not Pets 架構。
6. **[10:34] 客戶實戰**: 程式碼隔離分析與法律新創全員自建「幕僚長」Agent。
7. **[12:20] 記憶與 Dream API**: 引齊克果名言，以《Pokémon》證實離線修復鎖死記憶。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌────────────────────────────────────
│ 模型擅長 Bash/檔案 ──▶ 配安全沙盒、MCP 隔離與 Skills
│   ▼ 綁死單體容器 (Pet) ──▶ 長跑易潰且進度盡失
│   ▼ 改腦手分離 (Cattle) + 動態編排 (Flows/Outcomes)
│   ▼ 熱路徑寫入仍生矛盾 ──▶ 離線 Dreaming 回溯日誌修復
└────────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[00:49] 內部三度造輪子**: 內部工具、消費應用與平台反覆重寫底座，印證規模化斷層。
2. **[08:58] 容器崩潰重構**: Harness 綁入短壽容器常中斷；改 Checkpoint 重建沙盒成本極低。
3. **[14:01] 《Pokémon》記憶陷阱**: 無 Dreaming 誤記座標反覆受困；排程比對日誌修正後順利推進。

### ASR 聽力同音字/專業術語校正表
* **[00:09]** `hot path` ➔ `Hot Path（熱路徑）`（低延遲執行關鍵路徑）。
* **[06:42]** `hill climb` ➔ `Hill Climbing（爬山迭代）`（依指標調優 Harness）。
* **[07:48]** `affordance` ➔ `Affordance（可操作原語）`（模型自主調適介面）。
* **[08:42]** `brains hand split` ➔ `Brain-and-Hands Split（腦手分離）`（ASR 漏聽連接詞與複數）。
* **[13:44]** `Dream API` ➔ `Dreaming / Dreams API`（非同步離線記憶整合）。

### 事實主張提取與全聯網查證對照矩陣

* **[00:22] 事實主張 1：Anthropic 於 2026 年春季推出 Claude Managed Agents。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Anthropic 於 **2026 年 4 月 8 日**發布 Public Beta，提供託管沙盒與長週期會話平台。
  - **佐證來源**：[bnext.com.tw](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEsPRyMJ6TRyDrAISV5tkLBVcGh0Mqair0jZDtw669QpKyXg21h9XBeYtFSW3fj8wKf-DzIiKlly9PF6O-x2DNjBeZIKEqTmhX_f2DA77fqHTCjLcG7TtfbesT7PY26yHzYW02RS1jU-UBDPM2QsuQDeEhYtDPZWbo8WN3f)

* **[08:20] 事實主張 2：採「腦手分離」與「Cattle not Pets」架構取代單體容器。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：《Scaling Managed Agents》證實消除舊補丁債（Sonnet 4.5 重置邏輯於 Opus 4.5 失效），p50 TTFT 降約 60%、p95 降逾 90%；該詞出自 Bill Baker 與 Randy Bias。
  - **佐證來源**：[anthropic.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHswtnl-SO_5kyJlFY3M389QLxNirmxFoNbyDVsnUZD-9UJiGct7-H0NrlKB8jsF4zDU-dtLBVoF003ou3e2FoAhNDUsW2iBYl8YyKi0ojVqEO4medXzUcIY-JdX_WHFYuMzZ8iaz7s)

* **[03:53] 事實主張 3：Prompt Caching 顯著降低 Agent 成本與延遲。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：官方規格顯示設定 `cache_control` 後，快取讀取費率僅標準輸入 10%（省最多 90%），延遲降達 80%–85%。
  - **佐證來源**：[claude.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOG1U-4hefYeaNcn1hTaYhSW3vEYNBDg81izad-UMuJuo6U7S0dKXrtb0rkFYFQ8lVsWyapF_zp3JeZJqKX23VTg0eQYX4AiCOsBnz6FafNZngKj54zow0xfXs_im66icQePa4oZ3aJ2oND-tMsPz1IHV3VooJt4gh4Q==)

* **[12:35] 事實主張 4：齊克果名言「Life can only be understood backwards, but it must be lived forwards」。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：出自丹麥哲學家 Søren Kierkegaard 1843 年手稿，對應當下缺乏全域視角限制。
  - **佐證來源**：[uiowa.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH_Nib1GEhZD2TUt3OrQGiB28UtqOuOxDiEpgnpgqR5d7VQ2R2PUjdUshDm7TY0UiFshU77dFY3ZAX0qD9DM6DNqcoNR17VnFlZbjPD4TvDAZQbamSzePuzOUNETTlELyHOc-a0GXiERlZILfvYPBhr2LbdQQBsBE2nVw==)

* **[13:44] 事實主張 5：Dream API 讀取歷史日誌修復《Pokémon》錯誤記憶。**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Dreaming 讀記憶與最多 100 份逐字稿寫入獨立新版；《Pokémon Red》曾見舊模型囤積逾 400 份筆記於 Mt. Moon 受困，啟用後明顯改善。
  - **佐證來源**：[anthropic.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEk73mQyWhIek4wHOMvBP58Ll_5ibqaLeUDhEgyquZzeQjFpifd4oDqfQmNy0bOUp_lLKTiPf0glp3Yr9k3Av8cqBvK2aK3Un2QISTWwHR99RyOkrW6HM6F1FyawjQX_MTJCI0gllHYAmaVdI4U5_NB5RZ6)

### 隱形假設與邊界條件
* **隱形假設**: 預設企業接受平台鎖定，且長任務價值能攤平多代理人與離線整合成本。
* **邊界條件 (失效場景)**:
  * **超低延遲（< 500ms）**：遠端喚醒 Hands 與動態 Flows 延遲過高。
  * **高合規可重現性**：動態串接降低路徑確定性，不利稽核。
  * **高頻即時狀態**：排程 Dreaming 追不上毫秒級變動，易生髒讀。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 強調模型自組工作流彈性，卻淡化非確定性帶來的預算失控、除錯難度與廠商鎖定代價。
* **知識連接**: 將 **Event Sourcing**、**LSM-Tree Compaction** 與 **OS Microkernel** 移植至 AI 工程。
* **行動觸發**: 實作「雙階段記憶衛生管道」：執行期追加增量筆記，離線排程對照日誌產出新版記憶經 Diff 審核切換。

### 留白提問 (Guided Reflection)
* **提問 1**：模型動態決定 Flows 與子模型時，如何防止預算與權限失控？
  * **架構師視角 (引導思路)**：落實「控制面與資料面分離」。模型於資料面路由，但每次呼叫須經控制面確定性 Token 桶閘門與限域沙盒；觸及熔斷閥值即強制中止存 Checkpoint。
* **提問 2**：歷史日誌含雜訊或環境已變時，如何防止 Dreaming 產生級聯幻覺？
  * **架構師視角 (引導思路)**：採「Copy-on-Write 版控＋權威錨點」。不原地覆寫，強制以工具回傳（DB Schema、API 回應）覆蓋推測筆記，通過回歸 Evals 後才原子切換。

### 跨域映射
* 在 **儲存引擎（RocksDB）**，這叫 **LSM-Tree Compaction（熱寫入＋背景合併去重）**。
* 在 **計算神經科學**，這叫 **海馬迴—皮質睡眠鞏固（日間編碼、夜間整合）**。

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[08:58] 「寵物容器」到「牛群架構」**
   * *「Treating your infrastructure as cattle, not pets... restore a new instance from the checkpoints.」*
   * **推薦理由**: 揭露狀態綁死容器陷阱與重建解法。
2. **[12:35] 記憶哲學與《寶可夢》實證**
   * *「Life can only be understood backwards, but it must be lived forwards.」*
   * **推薦理由**: 點破「只寫不整」死穴，示範版控除錯。
3. **[05:36] Flows 與自定 Harness**
   * *「Flows makes basically the harness an affordance that Claude can tune and modify in a loop.」*
   * **推薦理由**: 預示從手寫 DAG 轉向 Outcomes 驅動 Flows。

## STRUCTURE MAP | 全片架構結構圖
```text
┌────────────────────────────────────
│ 核心命題：長週期 Agent 規模化與跨模型演進
│   ├── 1. 基礎設施: Brain-Hands-Session + Prompt Caching
│   ├── 2. 編排驗收: Flows (動態路由) + Outcomes (盲測驗收)
│   └── 3. 演化記憶: 熱路徑寫入 ➔ 離線 Dreaming ➔ 版控切換
└────────────────────────────────────
```

---

# Lessons from building agents on the Claude Platform (Architectural Deep Dive)

## 前言/背景
長週期 Agent 瓶頸已轉為「數小時運行下的狀態持久、模型折舊與記憶熵增」。Anthropic 歷經三次內部重建後，在 **Claude Managed Agents** 以穩定介面取代脆弱 Harness。

## 章節詳細技術拆解

### 主題一：Brain-Hands-Session 三層解耦與無狀態容錯
將單體容器（Pet）拆為三層合約：
1. **Session（持久日誌）**：Context 外 Append-Only 事件日誌與 Checkpoint，為唯一真實來源。
2. **Brain（無狀態推論）**：讀事件並設 `cache_control` 推論；崩潰時新實例讀日誌接手。
3. **Hands（即拋執行）**：沙盒與 MCP 抽象為 `execute(name, input)` 按需喚醒；憑證置平台金庫代理轉發，阻絕 Prompt Injection 竊密。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：免預熱容器，p95 首字延遲劇降；憑證隔離嚴密；免舊模型補丁債。
* **劣勢與成本 (Cons & Overheads)**：遠端呼叫增序列化延遲；須維運高可用日誌與快照。
* **選型建議**：適用長週期、不可信碼或多租戶平台；本機 CLI 維持單機行程。

### 主題二：Flows 動態編排與 Outcomes 獨立驗收
收斂任務拆解與品質評估：
* **Flows**：協調模型於執行期動態組裝分支、迴圈與 Map-Reduce，並做**異質路由**（旗艦決策、基線檢索）。
* **Outcomes**：定義 Rubric 由獨立評分器逐項檢查；未達標即回饋缺失重試，取代固定步數上限。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：應對長尾任務，異質派工有效壓低推論費。
* **劣勢與成本 (Cons & Overheads)**：評分與通訊增 Token 消耗，動態圖難靜態追蹤。
* **選型建議**：適合開放研究與重構；固定合規流程應維持確定性程式。

### 主題三：熱路徑編碼與離線「做夢（Dreaming）」整合
於版控 File Store 建立雙軌記憶：
1. **熱路徑編碼**：任務中低延遲寫入局部筆記。
2. **離線做夢（Dreaming API）**：排程讀記憶與最多 100 份逐字稿，消解矛盾並寫入**全新獨立版本**，經 Diff 稽核後切換。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：消除記憶衝突與鎖死，Copy-on-Write 可安全回滾。
* **劣勢與成本 (Cons & Overheads)**：重讀逐字稿耗離線算力，排程空窗存短暫不一致。
* **選型建議**：跨日長線協作必備；單次問答無需啟用。

## 總結與結論
* **核心技術洞察 1（基礎設施）**：視容器與 Harness 為可替換「牛群」，狀態外移不可變日誌方能跨模型升級。
* **核心技術洞察 2（編排策略）**：停寫舊模型補丁，轉向「Outcomes 準則」與「預算熔斷」，由 Flows 動態尋優。
* **核心技術洞察 3（記憶工程）**：落實「熱寫入＋離線做夢＋版控切換」，實現跨任務自我演化。

**Source URL:** https://www.youtube.com/watch?v=8Aoq6mJeAXI
