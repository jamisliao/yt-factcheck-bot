---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261124
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=NTV7cXbnFVA"
original_title: "EP490 - ReAct、CodeAct 怎麼選？Agent 設計模式的取捨｜史丹佛 CS329Z 第六堂精華"
channel: "AI懶人報"
video_id: "NTV7cXbnFVA"
duration: "未知長度"
domain: "AI工程"
---

# EP490 - ReAct、CodeAct 怎麼選？Agent 設計模式的取捨｜史丹佛 CS329Z 第六堂精華 (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/NTV7cXbnFVA/maxresdefault.jpg)

原始來源與影片：[EP490 - ReAct、CodeAct 怎麼選？Agent 設計模式的取捨｜史丹佛 CS329Z 第六堂精華](https://www.youtube.com/watch?v=NTV7cXbnFVA) | 創作者：AI懶人報

---

## SOURCE | 資訊源評估
* **準確性**: 高 - 摘自史丹佛 CS329Z 第六堂（Michael Ryan 為史丹佛 CS 博士生暨 DSPy 核心貢獻者），引用論文與 Pi 數據經全網查核高度吻合。
* **易理解性**: 高 - 依「Workflow → 推理與驗證 → 行動格式 → Context 治理 → Pi」推進，脈絡分明。
* **觀看策略建議**: 精讀「CodeAct vs JSON」與「KV Cache 與觀察遮蔽」，盤點現有框架冗餘度。

## NAPKIN | 餐巾紙
* **一句話**：Agent 設計是在「模型強度」與「Harness 複雜度」間權衡，以延遲和成本交換準確率與泛化力。
* **餐巾紙公式**：
$$\text{Utility} \approx f(\text{Model}) + g(\text{Harness}) - \lambda \cdot (\text{Noise} + \text{Cache Miss})$$
> **公式白話解析**：系統效能來自模型實力與 Harness 互補，但會被脈絡雜訊與 KV Cache 失效扣分；模型越強，Harness 越應極簡。
* **行動觸發**：以「固定切點觀察遮蔽」取代每輪 LLM 摘要，實測 Token 降幅與解題率。

### 餐巾紙草圖
```text
┌─────────────────────────────────────────
│ 模型實力 ◄─── 動態互補 ───► Harness 複雜度
│  ├─ 強模型 + RL 工具訓練    ├─ Workflow / 評審迴圈
│  └─ 弱開源模型              └─ 複雜規劃與防護
│ 演進：JSON ─► CodeAct ─► Pi 極簡 4 工具
└─────────────────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 面對 Workflow 與多種 Agent 模式，如何依模型實力做出最佳取捨？
* **核心答案**: 每種模式都在成本、延遲與準確率間交換；強模型配極簡 Harness（Pi）與程式碼行動，弱模型才需複雜外殼補強。
* **論證結構**: 從確定性 Workflow 到自主 Agent，再以實證論文與極簡框架 Pi 收斂。

### 章節/時間軸骨架
1. **[00:19] 破題哲學**: 模型強度與 Harness 呈逆向取捨，引 Martin Fowler 指模式僅為起點。
2. **[01:39] Workflow 五模式**: 拆解 Anthropic 五種編排，並以 STORM 展示多模式疊加代價。
3. **[05:07] 推理與檢查**: 回顧 ReAct 微調與 Reflexion 外部回饋，警示無工具自我修正退化。
4. **[07:57] 行動與規劃**: 對比 CodeAct 與 JSON，說明 ReWOO / LLMCompiler 現況演變。
5. **[11:18] Context 與 Pi**: 提出聚焦與 KV Cache 原則，剖析觀察遮蔽、漸進揭露與 Pi。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌─────────────────────────────────────────
│ Workflow 確定編排（高可控，低彈性）
│  ─► Agent 迴圈（須外部驗證器防幻覺）
│   ─► CodeAct（變數與迴圈合併多步）
│    ─► Context 治理（維持 KV Cache＋遮蔽觀察）
│     ─► 強模型配極簡 Harness（Pi 4 工具＋樹狀）
└─────────────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[04:23] STORM**: 疊加指揮者加工人、專家問答與平行大綱，涵蓋率勝 RAG，但呼叫倍增。
2. **[06:51] 無回饋修正**: 無外部驗證時，GPT-4 在 GSM8K 由 95.5% 跌至 89.0%。
3. **[08:49] CodeAct 評測**: 橫跨 17 模型，GPT-4 程式碼成功率 74%，遠勝 JSON 約 52%。
4. **[13:54] 《The Complexity Trap》**: SWE-bench Verified 觀察遮蔽不輸摘要，成本減半且零等待。

### ASR 聽力同音字/專業術語校正表
* **[00:19]** `harness` ➔ `Agent Harness`（外殼，含迴圈與脈絡組裝）。
* **[02:41]** `平行：分工與投票` ➔ `Parallelization: Sectioning & Voting`。
* **[03:01]** `指揮者加工人` ➔ `Orchestrator-Workers`（動態派工架構）。
* **[06:12]** `Reflexion` ➔ `Reflexion (Verbal RL)`（語言反思記憶取代微調）。
* **[11:51]** `KV 快取` ➔ `KV Cache`（前綴鍵值快取，變動即重算）。
* **[14:40]** `逐步揭露` ➔ `Progressive Disclosure`（按需載入完整 Skill）。

### 事實主張提取與全聯網查證對照矩陣

* **[00:45] 主張 1：Michael Ryan 為史丹佛 NLP 博士生、DSPy 核心貢獻者，CS329Z 為 Agent 工程課**
  - **查核評級**：【✅ 查證屬實】| 確為史丹佛 CS 博士生暨 `DSPy` 核心貢獻者，合授 CS329Z。[Michael Ryan 主頁](https://michryan.com/)
* **[05:31] 主張 2：ReAct 中 5,400 億模型純 Prompt 輸給只推理，微調小模型贏大模型 Prompt**
  - **查核評級**：【✅ 查證屬實】| HotpotQA 上 PaLM-540B 純 ReAct (27.4 EM) 略遜 CoT (29.4)；微調 PaLM-62B 超越前者。[arXiv:2210.03629](https://arxiv.org/abs/2210.03629)
* **[06:39] 主張 3：Reflexion 多步問答，「軌跡＋反思」比「僅看軌跡」多答對 8%**
  - **查核評級**：【✅ 查證屬實】| HotpotQA 消融實驗證實語言反思較僅給原始軌跡提升約 8%。[arXiv:2303.11366](https://arxiv.org/abs/2303.11366)
* **[06:53] 主張 4：《LLM 還不會自我修正推理》GPT-4 在 GSM8K 從 95.5 掉到 89 分**
  - **查核評級**：【✅ 查證屬實】| 無外部回饋時，GPT-4 由 95.5% 降至第一輪 91.5%、第二輪 89.0%。[arXiv:2310.01798](https://arxiv.org/abs/2310.01798)
* **[08:49] 主張 5：CodeAct 測試 17 模型，GPT-4 程式碼 74%、JSON 僅 52%**
  - **查核評級**：【⚠️ 部分不符 / 缺乏脈絡】| 確測 17 模型，GPT-4 用 CodeAct 達 **74.4%**；但 JSON 為 **53.7%**（純文字 **52.4%**），52% 屬混稱。[arXiv:2402.01030](https://arxiv.org/abs/2402.01030)
* **[10:09] 主張 6：ReWOO Token 少 5 倍準確率高 4%；LLMCompiler 快 3.7 倍**
  - **查核評級**：【✅ 查證屬實】| ReWOO 達 5x 效率與 +4% 準確率；LLMCompiler 藉 DAG 加速 3.7x。[ReWOO](https://arxiv.org/abs/2305.18323) / [LLMCompiler](https://arxiv.org/abs/2312.04511)
* **[13:10] 主張 7：JetBrains《The Complexity Trap》顯示觀察遮蔽成本減半且不輸摘要**
  - **查核評級**：【✅ 查證屬實】| 觀察佔 SWE Agent 脈絡 84%，遮蔽省半價且媲美摘要（摘要易拉長軌跡 15%）。[arXiv:2508.21433](https://arxiv.org/abs/2508.21433)
* **[15:24] 主張 8：Pi 僅預設 4 工具，無 subagent/權限確認，採樹狀 Context**
  - **查核評級**：【✅ 查證屬實】| Mario Zechner 之 `Pi` 系統提示 <1,000 tokens，僅內建 `read/write/edit/bash` 與 `/tree`。[pi.dev](https://pi.dev/)

### 隱形假設與邊界條件
* **隱形假設**: 模型已受寫碼與工具 RL 訓練，且環境允許試錯。
* **邊界條件 (失效場景)**: (1) 金融/維運無權限確認易誤刪；(2) 無外部 Oracle 時自我檢查易發散；(3) 參數高度動態時 ReWOO 失效。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 讚賞 Pi 極簡時，低估企業落地的沙盒隔離、稽核與 Prompt Injection 防禦成本。
* **知識連接**: 同構於作業系統「微核心（Microkernel）」——智能交給強模型，外殼維持極小正交原語。
* **行動觸發**: 刪除框架冗餘 Plan/Todo 狀態機，確定性流程寫成 Workflow，開放節點置入「CodeAct＋外部驗證」。

### 留白提問 (Guided Reflection)
* **提問 1**：受限隱私只能用本地小模型（8B~32B）時，應投資軌跡微調還是複雜 Harness？
  * **架構師視角 (引導思路)**：看「流程變動率」。SOP 穩定時微調延遲與成本最低；規則頻變時，採 Workflow 分流配 Schema 驗證更具敏捷性。
* **提問 2**：觀察遮蔽省 Token，但逐輪替換舊觀察會破壞前綴 KV Cache，如何兼顧？
  * **架構師視角 (引導思路)**：採**分塊固定切點遮蔽（Epoch Masking）**——命中 10～15 輪後再於固定邊界整批遮蔽，攤銷重算成本。

### 跨域映射
* 在 **編譯器架構**，ReAct vs ReWOO/LLMCompiler 對應 **循序解釋執行 vs 靜態依賴圖亂序平行**。
* 在 **作業系統記憶體**，KV Cache 與觀察遮蔽對應 **快取局部性與分頁置換演算法**。

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[00:19] Harness 與模型強度的逆向取捨**
   * *「最好的模型只需要很簡單的 harness，比較差的模型反而需要更好的 harness。」*
   * **推薦理由**: 定義 Agent 演進法則，破除過度設計迷思。
2. **[07:57] CodeAct 與 JSON 的世代對決**
   * *「上一步的結果存成變數，直接交給下一步，不用每次都經過模型。」*
   * **推薦理由**: 點出 JSON 迴圈與狀態瓶頸，解釋強模型偏好寫碼的原因。
3. **[11:51] KV Cache 連續性與觀察遮蔽**
   * *「只要前面那段 context 沒變，模型就不用重算；你一改前面的內容，後面全部要重算。」*
   * **推薦理由**: 串聯脈絡管理與推論成本，揭露改寫前綴的代價。

## STRUCTURE MAP | 全片架構結構圖
```text
┌────────────────────────────────────
│ CS329Z 第六堂：Agent 設計模式取捨
│ ├─ 1. Workflow: Chaining/Routing/Parallel/
│ │     Orchestrator/Evaluator (STORM)
│ ├─ 2. 自主與驗證: ReAct / Reflexion & CRITIC
│ ├─ 3. 行動與規劃: JSON ─► CodeAct (74.4%)
│ ├─ 4. Context: 事件流 / 分塊遮蔽 / Skills
│ └─ 5. 極簡 Pi: 4 工具 + 樹狀對話 + 全自動
└────────────────────────────────────
```

---

# EP490 - ReAct、CodeAct 怎麼選？Agent 設計模式的取捨｜史丹佛 CS329Z 第六堂精華 (Architectural Deep Dive)

## 前言/背景
生產級 Agent 常過度框架化，導致高延遲與巨額 Token 帳單。CS329Z 第六堂從延遲、成本、準確率與安全四維度建立選型基準。

## 章節詳細技術拆解

### 1. 行動空間：JSON Tool Calling vs. CodeAct
傳統 JSON 呼叫每步須返回 LLM 重算 Attention，迴圈成本劇增。CodeAct 將工具化為函式，把控制流下放直譯器一次完成：

```python
# CodeAct 單次行動封裝跨四國比價迴圈（僅 1 次 LLM 生成）
countries = ["US", "Japan", "Germany", "India"]
best = min(((convert_usd(get_price(c), get_rate(c), c), c) for c in countries), key=lambda x: x[0])
print(f"Best deal: {best[1]} (${best[0]:.2f})")
```

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：消弭往返延遲與重複 Token，支援迴圈與變數傳遞，成功率大增（74.4% vs JSON 53.7%）。
* **劣勢與成本 (Cons & Overheads)**：須維運沙盒防越權；過多 API 簽名易稀釋注意力。
* **選型建議**：數據與檔案批次作業選 CodeAct/`bash`；高合規固定參數交易選 JSON Schema。

### 2. 脈絡治理與 KV Cache：分塊觀察遮蔽
Coding Agent 約 84% 脈絡為工具日誌。LLM 摘要易抹除錯誤堆疊並拉長軌跡 15%，不如維持 Append-only 事件流並於固定切點程式化遮蔽：

```python
def project_context(events: list[dict], keep_tail: int = 6, epoch: int = 10) -> list[dict]:
    """對齊固定 epoch 切點遮蔽舊觀察，維持前綴 KV Cache 命中率。"""
    cutoff = max(0, ((len(events) - keep_tail) // epoch) * epoch)
    return [
        {"role": "tool", "content": f"[Archived {e['tool']}: {e['lines']} lines]"}
        if i < cutoff and e["role"] == "tool" else e
        for i, e in enumerate(events)
    ]
```

配合 Skill **Progressive Disclosure**（僅放名稱簡介，觸發才 `read` 規則），兼顧聚焦與穩定。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：零摘要延遲，成本減半且保留近期除錯訊號；固定切點降 KV Cache 重算。
* **劣勢與成本 (Cons & Overheads)**：重看舊檔須重讀；超長任務仍須偶發摘要歸檔。
* **選型建議**：除錯代理預設「事件流＋分塊觀察遮蔽」；獨立冗長檢索才隔離至 Subagent。

### 3. 驗證迴圈與極簡 Harness：Workflow vs. Pi
無外部回饋自我修正會將對題改錯（GSM8K 95.5% → 89.0%），修正須綁定編譯器或測試等外部 Oracle。配完整 RL 訓練前沿模型時，Pi 僅憑 `read/write/edit/bash` 與 `/tree` 即達高可用性。

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：極簡架構降維護債；樹狀紀錄支援分支重試；模型升級即釋放上限。
* **劣勢與成本 (Cons & Overheads)**：弱模型易崩跌；無權限確認在非沙盒環境具誤刪風險。
* **選型建議**：固定 SOP 企業管線選 Anthropic Workflow；資深開發者於隔離環境配強模型選 Pi；弱模型以微調或強流程補足。

## 總結與結論
* **核心技術洞察 1**：Model Strength 與 Harness Complexity 呈逆向互補，架構應投資乾淨原語與模型替換彈性，而非繁瑣狀態機。
* **核心技術洞察 2**：以 CodeAct／Bash 取代單步 JSON 輪詢並配沙盒隔離，可大幅降低延遲與拉高複合任務成功率。
* **核心技術洞察 3**：脈絡治理以「KV Cache 前綴穩定＋分塊觀察遮蔽＋Skill 漸進揭露」為標配，嚴禁無外部 Oracle 的自我修正。

**Source URL:** https://www.youtube.com/watch?v=NTV7cXbnFVA
