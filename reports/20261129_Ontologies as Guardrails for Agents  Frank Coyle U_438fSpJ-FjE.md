---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261129
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=438fSpJ-FjE"
original_title: "Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley"
channel: "AI Engineer"
video_id: "438fSpJ-FjE"
duration: "未知長度"
domain: "AI工程"
---

# Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/438fSpJ-FjE/maxresdefault.jpg)

原始來源：[Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley](https://www.youtube.com/watch?v=438fSpJ-FjE) | 創作者：AI Engineer

---

## SOURCE | 資訊源評估
* **準確性**: 中高 - Dr. Frank Coyle（UC Berkeley 講師）於程式定理與 W3C 語意棧論述精準；僅開場錯置 Apple II 首展年（1977 vs 1983）與 6502 廠商（MOS Technology vs Motorola），且將 Borst (1997) 本體定義歸功 Gruber。
* **易理解性**: 高 - 以「熱狗算不算三明治」、「Pick and Roll」與「盒中大腦」將本體論化為資料流護欄。
* **觀看策略建議**: 略過前 5 分鐘暖場，精讀 **07:27–13:15（迴圈與 Hooks）** 與 **15:25–25:50（四階階梯與工具鏈）**。

## NAPKIN | 餐巾紙
* **一句話**：LLM 取得迴圈控制權即具圖靈完備威力，唯有用本體論在迴圈外部設下確定性護欄，方能建構可控的神經符號 Agent。
* **餐巾紙公式**：
$$\text{Reliable Agent} = \underbrace{\text{LLM}_{\text{prob}}(\text{Tokens}) \circlearrowright \text{Loop}}_{\text{內部機率推理（圖靈完備）}} \;\cap\; \underbrace{\text{Hooks}(\text{Pydantic} + \text{SHACL} + \text{SPARQL} + \text{SWRL})}_{\text{外部確定性本體護欄}}$$
> **公式白話解析**：Agent 威力來自迴圈呼叫工具（$\circlearrowright$）；可靠性取決於外部護欄於迴圈節點強制執行語法、形狀、事實與規則約束。
* **行動觸發**：盤點 Agent `while` 迴圈，在 `PreToolUse`/`PostToolUse` 掛載 Pydantic 與形狀驗證，並借用 `schema.org` 建置術語表。

### 餐巾紙草圖
```text
┌──────────────────────────────────────────────────
│ [User Prompt] ==(UserPromptSubmit)==> [LLM]
│    ▲                                    │ (tool_use)
│    │                                    ▼
│ (PostToolUse: SPARQL+PROV-O)     (PreToolUse: Pydantic+SHACL)
│    ▲                                    │
│    └──── [Tool / KG] <═══(驗證通過)═════▼
└──────────────────────────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: LLM 乃機率模型且必生幻覺，賦予其迴圈控制權後如何確保行動合乎領域邏輯？
* **核心答案**: 採「內部機率推理、外部邏輯約束」神經符號架構，藉資料流 Hooks 與本體工具鏈執行確定性攔截。
* **論證結構**: 歷史類比 ➔ Böhm–Jacopini 定理 ➔ Data Flow 與 Hooks ➔ 四階本體工具鏈。

### 章節/時間軸骨架
1. **[00:13] 源流**: 類比 1983 電腦展與當代 AI，點出 Agentic AI 與 Ontology 合流為 Neurosymbolic AI。
2. **[03:27] LLM 本質**: 非資料庫而是 4096 維潛在空間機率模型，幻覺屬系統本質。
3. **[05:22] 迴圈威力**: 引 Böhm–Jacopini 定理與 Loop Engineering，指出 `while` 迴圈賦予圖靈完備性。
4. **[09:03] Data Flow 與 Hooks**: 拆解 `stop_reason == tool_use`，利用 Claude Hooks 攔截。
5. **[13:23] 熱狗難題與四階階梯**: 強調詞彙共識，提出分類學 ➔ 本體 ➔ 知識圖譜 ➔ 護欄階梯。
6. **[16:21] Pick and Roll 與工具鏈**: 借用 `FOAF`/`schema.org`/`SKOS`，串接 `RDFS`/`OWL`/`Pydantic`/`SHACL`/`SPARQL`/`SWRL`/`ODRL`/`PROV-O`。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌──────────────────────────────────────────────────
│ 1. LLM 活在機率空間，幻覺不可消除
│   ├─> 2. Böhm–Jacopini 證明「循序+條件+迴圈」圖靈完備
│   └─> 3. 拆解迴圈為 Data Flow，藉 Hooks 攔截工具邊界
│         └─> 4. 以 RDFS/OWL 建模並藉 Pydantic/SHACL 驗證
└──────────────────────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[06:24] Böhm–Jacopini 定理**: 循序、條件與迴圈具圖靈可計算性，解釋 LLM 接上迴圈的風險本質。
2. **[10:05] `stop_reason` 機制**: `tool_use` 時控制權交回宿主程式，提供驗證輸入與語意的邊界。
3. **[18:36] Onto Explorer**: 輸入領域文字即可比對 `FOAF`（12 詞彙）、`SKOS`、`PROV-O` 加速建模。

### ASR 聽力同音字/專業術語校正表
* **[00:53]** `Computer Fair` ➔ **`Computer Faire`** | **[06:24]** `Beam and Jacopini` ➔ **`Böhm and Jacopini`**
* **[07:14]** `Open Law` ➔ **`OpenClaw`** | **[11:27 / 24:26]** `Shackle` ➔ **`SHACL`** | **[24:29]** `Sparkle` ➔ **`SPARQL`**
* **[18:27]** `SCOs` ➔ **`SKOS`** | **[18:40]** `TO/Anto Explorer` ➔ **`Onto Explorer`** | **[18:54]** `JS people` ➔ **`jazz people`**
* **[24:33]** `Swirl` ➔ **`SWRL`**（語意規則語言） | **[24:45]** `pedantic` ➔ **`Pydantic`**

### 事實主張提取與全聯網查證對照矩陣
* **[00:38–01:25] 主張 1：1983 年 West Coast Computer Faire 上 Motorola 推 6502，Jobs/Wozniak 展示 Apple II。**
  - **查核評級**：【⚠️ 部分不符 / 缺乏脈絡】
  - **事實說明**：Apple II 首秀於 **1977 年 4 月首屆展覽**；**6502 由前 Motorola 工程師於 MOS Technology 推出（1975）**。
  - **佐證來源**：[Wikipedia](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEYUUcCEvXhQiG1yeb7akLR6YU3hF8VMAh_5ZzCElOyLkRwYt2Ubf1olJIug3GPcB8fNW6KLk13Ri23DdK4xmwJsxYKoWN5YHe5SUJ1qXNx4wpe48FmV-7nHSNF2gurWoPBy4hdBauQE9xhL1gx)
* **[02:34–02:38] 主張 2：Tom Gruber 定義本體為「a formal specification of a shared conceptualization」。**
  - **查核評級**：【⚠️ 部分不符 / 缺乏脈絡】
  - **事實說明**：Gruber（1993）原文為 *"an explicit specification of a conceptualization"*；*"formal"* 與 *"shared"* 乃 **Borst（1997）** 增修。
  - **佐證來源**：[ResearchGate](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH2FBTZBc4pC5f4n2Hz1nRRigXpUi88UV5P0mTmp8x6OwBzyMRmHbuPtrtUQsyceO8bUcyamzQWSvJWINlV-d1VGw6b16vONovH1MYzKtiCbgCQOjjrxEZRFM5RTDNRBg1EHY19Ck52ex7REwen1E-A6AzSSpYGQPlNBwqKg2FDydVj2A==)
* **[06:24–06:45] 主張 3：Böhm 與 Jacopini 證明循序、條件與迴圈具圖靈可計算性。**
  - **查核評級**：【✅ 查證屬實】
  - **事實說明**：1966 年結構化程式定理證明該三結構可實作任何可計算函式，無需 `GOTO`。
  - **佐證來源**：[Wikipedia](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEbFYQedU5s4iH3hpQuCGKxorccshILRCum2YRCdDdo5qhFs_VGj-nOSYE_k2-WjVeJPhq6mTAAJO_CjNZJm5C4d8Lvcb3c6iJdCM1MPBDf4QJJR7mrb8fDPvE98Wn53GgCT2UiAoq5GHnWB5lL6g==)
* **[07:08–07:16] 主張 4：Boris Cherny 與 Peter Steinberger 倡導從寫 Prompt 轉向設計迴圈（Loops）。**
  - **查核評級**：【✅ 查證屬實】
  - **事實說明**：Claude Code 與 OpenClaw 作者均發表相近 Loop Engineering 論述。
  - **佐證來源**：[Addy Osmani](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHLCY5qzQL0FgariyI24CtEAngxjp6QpqEli8r4bE-Mw7OWyTxgAOjU3wFlJkRSN3NQxjsPiDHA5X-UDBwfqFNu-KxNUn_fY_EdRxyLBOmJtlh9oXF7a0Mtae-mItfjUepEZw==)
* **[11:36–13:10] 主張 5：Claude 提供 `SessionStart`、`UserPromptSubmit`、`PermissionRequest`、`PreToolUse`、`PostToolUse` Hooks。**
  - **查核評級**：【✅ 查證屬實】
  - **事實說明**：Claude Code 支援透過 `settings.json` 掛載上述事件，並以 `exit code 2` 阻斷執行。
  - **佐證來源**：[Claude Docs](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHrA5MmbuhkH9OlaSDc_7qsawAcwAmLsrj_KheIdZLV-Li6yaHulxo6Pm7T8bfeIxCDj4jBj_XXz05YwVHYLSQRfAQZcyO9x1r380jZhM5o5g4Rh-OLrmhmBPea)
* **[24:20–26:05] 主張 6：`RDFS`/`OWL`/`SHACL`/`SPARQL`/`SWRL`/`ODRL`/`PROV-O` 構成語意治理鏈；片尾名言出自 Corita Kent。**
  - **查核評級**：【✅ 查證屬實】
  - **事實說明**：皆為 W3C 語意標準；*"Nothing is a mistake... only make"* 亦確為 Corita Kent 十大守則第 6 條。
  - **佐證來源**：[W3C SHACL](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHc6SjcSyUD7y2sox3lxFv2DQg_pb20AEP7ioSGmZxdc96QUjrAXnaobD64cfIfnFmn2OFzjRxl7SvsVPjKldOggMOe6X0iLAmCDPdKIEQkLnv6OEWb6clge2IK)

### 隱形假設與邊界條件
* **隱形假設**: 業務規則可無歧義形式化，且系統可容忍圖查詢與規則推論延遲。
* **邊界條件**: 探索性任務維護本體成本過高；誤將**開放世界假設（OWA）的 OWL** 當欄位檢查器將靜默失效，必改採**封閉世界（CWA）的 SHACL/Pydantic**。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 低估**本體演化飄移（Ontology Drift）與知識獲取成本**，亦未提 SWRL 的不可判定性與效能風險。
* **知識連接**: 本質上融合 **DDD 統一語言**、**靜態型別合約** 與 **W3C Semantic Web**。
* **行動觸發**: 將業務不變量抽離 Prompt，下沉為 `PreToolUse` Hook 中的 Pydantic 與 SHACL 驗證。

### 留白提問 (Guided Reflection)
* **提問 1**：護欄過嚴導致 Agent 反覆被 `exit 2` 退回並耗盡 Token 時，如何設計自癒機制？
  * **架構師視角 (引導思路)**：比照編譯器診斷，SHACL/Pydantic 應回傳最小修正建議與合法 SKOS 詞彙，並在迴圈層加設 Circuit Breaker（連續 3 次違規轉人工覆核）。
* **提問 2**：在 MCP 工具生態下，本體護欄應內嵌於 MCP Server，還是獨立為跨 Agent Policy Plane？
  * **架構師視角 (引導思路)**：單一 JSON Schema 無法防範跨工具狀態越權；應建置 **Semantic Policy Gateway**，以統一 URI 實體驗證跨工具因果與 ODRL 權限。

### 跨域映射
* 在 **領域驅動設計（DDD）**，這叫 **統一語言與限界上下文（Bounded Context）**
* 在 **零信任網路安全**，這叫 **策略執行點（PEP）與 Policy-as-Code**

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[06:24–09:52] Böhm–Jacopini 定理與迴圈資料流**
   * *「Think of the agent loop as a data flow, then you now have the opportunity to put your guardrails between the steps of the loop.」*
   * **推薦理由**: 用電腦科學基礎定理直指 Agent 風險本質與攔截點。
2. **[15:24–16:20] 四階本體建構階梯**
   * *「Agree on your glossary... taxonomy, then ontology, then knowledge graph, and once that's done, guardrails.」*
   * **推薦理由**: 點破術語對齊永遠優先於寫規則。

## STRUCTURE MAP | 全片架構結構圖
```text
┌──────────────────────────────────────────────────
│ [LLM 本質] 4096 維潛在空間機率模型 (幻覺必然)
│     │ (+ 迴圈控制權：Böhm–Jacopini 圖靈完備)
│     ▼
│ [資料流攔截] UserPromptSubmit -> PreToolUse -> Tool -> PostToolUse
│                                     │
│                                     ▼
│ [本體護欄棧] Taxonomy -> Ontology -> KG -> SHACL/Pydantic/SWRL
└──────────────────────────────────────────────────
```

---

# Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley (Architectural Deep Dive)

## 前言/背景
當機率性 LLM 接管 `while` 迴圈，Prompt 提示無法防止語意越權。本節拆解如何以生命週期 Hooks 結合 W3C 本體技術棧建構確定性護欄。

## 章節詳細技術拆解

### 1. Agent 控制迴圈與 Hooks 確定性攔截
API 層 Agent 是依 `stop_reason` 驅動的狀態機；於 `PreToolUse` 與 `PostToolUse` 插入驗證即可不改模型強制執行合約：
```python
from pydantic import BaseModel, Field, ValidationError

class RefundReq(BaseModel):
    order_id: str = Field(pattern=r"^ORD-\d{6}$")
    amount: float = Field(gt=0, le=5000.0)

def guarded_loop(client, msgs, tools, shacl):
    while (res := client.messages.create(model="claude-sonnet-4-5", messages=msgs, tools=tools)).stop_reason == "tool_use":
        for blk in [b for b in res.content if b.type == "tool_use"]:
            try:
                req = RefundReq.model_validate(blk.input)  # 語法驗證
                shacl.assert_valid(blk.name, req)          # 形狀驗證
                out = run_tool(blk.name, req)
                verify_sparql(out)                         # 事實核對
            except (ValidationError, ValueError) as e:
                out = {"blocked": True, "reason": str(e)}  # 回灌自癒
```
Claude Code 可於 `.claude/settings.json` 配置 Hook（`exit code 2` 強制攔截並將 `stderr` 回報模型）：
```json
{
  "hooks": {
    "PreToolUse": [{ "matcher": "Edit|Write|Bash", "hooks": [{ "type": "command", "command": "python3 .claude/hooks/shacl_guard.py" }] }],
    "PostToolUse": [{ "matcher": ".*", "hooks": [{ "type": "command", "command": "python3 .claude/hooks/prov_logger.py" }] }]
  }
}
```
#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：安全驗證移出 Prompt，防禦 Prompt Injection 誘導非法參數。
* **劣勢與成本 (Cons & Overheads)**：每次呼叫增子行程與圖驗證延遲，回饋不良易耗費重試 Token。
* **選型建議**：寫入、金流與系統指令必選 `PreToolUse` 強攔截；唯讀檢索採輕量型別檢查即可。

### 2. 四階本體護欄與 OWA / CWA 雙軌協作
透過 Pick and Roll 複用 `schema.org`、`FOAF`、`SKOS` 後，須嚴分 **OWL 推論** 與 **SHACL 驗證**：
1. **RDFS / OWL（開放世界 OWA）**：藉 `rdfs:domain`/`range` 推導類別，用 `owl:TransitiveProperty`、`owl:inverseOf`、`owl:sameAs` 對齊同義詞；但因 OWA 視缺漏為未知而非錯誤，**不可直接當護欄**。
2. **SHACL（封閉世界 CWA）+ SPARQL / SWRL / PROV-O**：以 SHACL 強制基數與類別限制，搭配 SPARQL 核對事實、SWRL 推論規則、PROV-O 留存血緣、ODRL 控管授權：
```turtle
@prefix sh: <http://www.w3.org/ns/shacl#> .
@prefix ex: <http://example.org/commerce#> .

ex:RefundShape a sh:NodeShape ;
    sh:targetClass ex:Refund ;
    sh:property [ sh:path ex:approvedBy ; sh:class ex:EliteAgent ; sh:minCount 1 ] .
```
#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：消除跨 Agent 語意飄移，產出金融醫療稽核所需之 `PROV-O` 證據鏈。
* **劣勢與成本 (Cons & Overheads)**：大規模 SWRL 推論具效能瓶頸與不可判定風險，且須維護本體檔。
* **選型建議**：中小型團隊採「`schema.org` 命名 + `Pydantic` + 輕量 SHACL」覆蓋 80% 需求；跨系統合規平台再導入完整 `SWRL + ODRL + PROV-O`。

## 總結與結論
* **核心技術洞察 1**：Agent 風險源自「機率模型掌握圖靈完備迴圈」，防禦重心須下沉至 `PreToolUse`/`PostToolUse` 邊界。
* **核心技術洞察 2**：依「Taxonomy ➔ Ontology ➔ KG ➔ Guardrails」四階落地，優先複用標準詞彙克服冷啟動。
* **核心技術洞察 3**：嚴分推論與攔截——RDFS/OWL 負責語意擴充，Pydantic 與 CWA 的 SHACL 擔任守門員，PROV-O 留存稽核軌跡。

**Source URL:** https://www.youtube.com/watch?v=438fSpJ-FjE
