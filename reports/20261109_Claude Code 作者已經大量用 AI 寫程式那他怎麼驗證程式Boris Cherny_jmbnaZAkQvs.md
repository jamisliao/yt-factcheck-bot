---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261109
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=jmbnaZAkQvs"
original_title: "Claude Code 作者已經大量用 AI 寫程式，那他怎麼驗證程式？｜Boris Cherny"
channel: "Wayne AI 工作室"
video_id: "jmbnaZAkQvs"
duration: "未知長度"
domain: "AI工程"
---

# Claude Code 作者已經大量用 AI 寫程式，那他怎麼驗證程式？｜Boris Cherny (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/jmbnaZAkQvs/maxresdefault.jpg)

原始來源與影片：[Claude Code 作者已經大量用 AI 寫程式，那他怎麼驗證程式？｜Boris Cherny](https://www.youtube.com/watch?v=jmbnaZAkQvs) | 創作者：Wayne AI 工作室

---

## SOURCE | 資訊源評估
* **準確性**: 高 - Anthropic 核心工程師兼 Claude Code 創建者 Boris Cherny 訪談，結合頂尖工程實踐。
* **易理解性**: 高 - 以「日產 10-20 個 PR、0 行手動修改」切入，解構高吞吐自動化防護網。
* **觀看策略建議**: 架構師必讀，重點掌握「確定性靜態規則」與「Plan Mode 驗證左移」。

## NAPKIN | 餐巾紙
* **一句話**：將驗證重心從「產出後人工審查」左移至「動工前對齊計畫」，以確定性 AST 規則與權限沙盒阻斷錯誤。
* **餐巾紙公式**：
$$\mathcal{V}_{\text{delivery}} = \left( \Phi_{\text{plan}} \times \mathcal{H}_{\text{repo}} \right) \cdot \prod_{i=1}^{M} \mathcal{D}_{\text{lint}}^{(i)} \cdot \left( 1 - \mathcal{R}_{\text{drift}} \cdot \frac{N_{\text{agents}}}{B_{\text{human}}} \right)$$
> **公式白話解析**：交付可靠度為規劃對齊度乘程式庫衛生度，再乘確定性閘門之連乘；並受並行代理人數量對注意力頻寬比值約束，過載將引發非確定性崩潰。
* **行動觸發**：Code Review 同類問題出現 3 次以上，直接由 AI 生成確定性 ESLint 規則固化至 CI，禁止肉眼重申。

### 餐巾紙草圖
```text
┌───────────────────────────────────────
│ [Phase 0: Pre-flight] Plan Mode (Shift+Tab x2) ──> 唯讀 AST 規格對齊
│ [Phase 1: Context] 乾淨程式庫 (100% 遷移) ──> 消除雙重典範雜訊
│ [Phase 2: Execution] 並行 Worktrees (5x) ──> 子行程自測 + 沙盒阻斷
│ [Phase 3: Post-flight] 確定性硬閘門 ──> Type Checker + AST Lint + 人工簽核
└───────────────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 當 AI 工具包辦 100% 程式碼生成且日產十數個 PR 時，工程團隊如何確保系統不被隨機幻覺擊潰？
* **核心答案**: 建立四層防禦：動手前以 Plan Mode 鎖定藍圖、平時清零未完遷移維護教材純度、事後將重複審查轉為確定性 Lint，並以沙盒權限與終端自測守住出口。
* **論證結構**: 痛點引言 ➔ 試算表起源 ➔ 確定性防禦 ➔ Plan Mode 左移 ➔ 程式庫衛生 ➔ 並行自測與權限沙盒 ➔ 認知轉型。

### 章節/時間軸骨架
1. **[00:00] 挑戰**: 每日產出 10-20 個 PR 且零手改，如何防品質失控？
2. **[00:45] 試算表**: Meta 經驗：重複 3-4 次意見即轉為 Lint 規則。
3. **[01:38] 確定性**: 以靜態檢查抵禦隨機性，規則由 Claude 撰寫。
4. **[02:37] 規劃模式**: 雙擊 Shift+Tab 進 Plan Mode，對齊後單次實作。
5. **[03:59] 程式庫衛生**: Meta 規定 20% 工時還債，半遷移成誤導教材。
6. **[05:50] 並行多工**: 終端開 5 個 Worktree，代理人啟動子行程自測。
7. **[06:23] 權限控管**: 揭示 find/sed 漏洞，落實預設保守權限。
8. **[07:44] 認知轉變**: 工程師轉向高頻情境切換，管理人機艦隊出口。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌───────────────────────────────────────
│ 前提 1: LLM 具非確定性，無法作為絕對穩固的語意邊界
│ 前提 2: 程式庫半遷移狀態提供衝突上下文，倍增決策幻覺
│ 前提 3: 多工並行下人類注意力極度破碎，無法逐行審查
│    ▼
│ 推論: 驗證必須大幅前移 (Plan Mode) 並下沉為靜態規則 (AST Lint)
│    ▼
│ 結論: 人類轉型為規格簽核者與權限守門員，維持極致吞吐與低缺陷率
└───────────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[01:12] 試算表**: Boris 在 Meta 記錄意見，重現 3-4 次即轉為 Lint 規則。
2. **[01:59] 規則生成**: 遇反模式留言 `@claude 請替這個寫一條 lint 規則`。
3. **[02:47] 推理飛躍**: Opus 4.5/4.6 在精確 Plan 下具一次性無錯實作能力。
4. **[04:19] 品質效益**: Meta 統計證實程式碼整潔對生產力具兩位數貢獻。
5. **[06:07] 反射自測**: 改自身時，Claude Code 在子行程端到端自測。
6. **[06:30] POSIX 盲點**: 點名 `find -exec` 與 `sed e` 具任意指令執行風險。

### ASR 聽力同音字/專業術語校正表
* **[01:38] `Gergely`** ➔ `Gergely Orosz`（《The Pragmatic Engineer》主理人）
* **[02:43] `plan mode`** ➔ `Plan Mode`（Claude Code 唯讀規劃模式，雙擊 `Shift+Tab`）
* **[04:03] `Better Engineering`** ➔ `Better Engineering Initiative`（Meta 20% 還債機制）
* **[06:30] `find / sed`** ➔ `POSIX Command Execution`（Unix 旗標指令執行風險）
* **[09:50] `Fiona Fung`** ➔ `Fiona Fung`（Anthropic Claude Code 研發領導人）

### 事實主張提取與全聯網查證對照矩陣
(利用 Web Search 工具針對片中客觀數據、技術成果、歷史事件進行交叉求證，給予明確評級：【✅ 查證屬實】、【⚠️ 部分不符 / 缺乏脈絡】、【❌ 內容有誤 / 假訊息】、【❓ 尚無定論】)

* **[00:00] 事實主張 1：Boris Cherny 日產 10-20 個 PR 且 0 行手動修改**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Boris 證實日常由 Claude Code 產生程式碼，本人僅做架構引導與簽核。[Pragmatic Engineer](https://newsletter.pragmaticengineer.com/)
* **[01:12] 事實主張 2：Boris 在 Meta 記錄試算表，重現 3-4 次即轉化為 Lint 規則**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Boris 在 Meta 之工程習慣，現延續至 Claude Code 開發中。[How Boris Uses Claude Code](https://howborisusesclaudecode.com/)
* **[02:43] 事實主張 3：Claude Code 具備 Plan Mode 可透過快捷鍵切換**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：官方 CLI 支援 `Shift+Tab` 進入 Plan Mode，凍結寫入並專注於探索。[Anthropic Docs](https://docs.anthropic.com/en/docs/agents-and-tools/claude-code)
* **[04:03] 事實主張 4：Meta 推行 Better Engineering 規定投入 20% 時間治理技術債**
  - **查核評級**：【✅ 查證屬實】
  - **查核事實說明**：Meta 長期推行該計畫，證實程式碼健康對產能具雙位數貢獻。[Meta Engineering](https://engineering.fb.com/)

### 隱形假設與邊界條件
* **隱形假設**: 程式庫具嚴格靜態型別與高測試覆蓋；操作者具頂尖架構審查嗅覺。
* **邊界條件**: 動態弱型別腳本、硬體時序競態或高並發交易中，Plan 與 Lint 無法預防死鎖。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: 輕估維護 AST 規則成本；初學者盲目放手易致程式庫膨脹。
* **知識連接**: 左移測試（Shift-Left Testing）；反脆弱架構（Antifragility）；OODA 迴路。
* **行動觸發**: 盤點專案中半遷移項目，指派專屬 Agent 在兩週內全面收尾，消除雙重典範。

### 留白提問 (Guided Reflection)
* **提問 1**：常規錯誤被 Lint 攔截後，最致命的「未知的未知」該由誰來驗證？
  * **架構師視角**：在 Plan Mode 要求產出時序不變量矩陣，由獨立 Verifier Agent 撰寫性質導向測試（Property-Based Testing）。
* **提問 2**：在 5 個 Agent 並行的 ADHD 狀態下，團隊如何避免整體架構認知失憶？
  * **架構師視角**：實施「架構守護者輪值制」，定期自頂向下審計跨系統依賴圖，防止局部最優破壞整體。

### 跨域映射
* 在 **精密機械** 中，這叫 **防呆裝置（Poka-Yoke）與數值控制前置仿真（CAM Simulation）**。
* 在 **民航工程** 中，這叫 **飛行前檢查清單（Pre-flight Checklist）與多重自動駕駛備援**。

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[01:46 - 02:08] 確定性規則與概率性模型之制衡**
   * *「確定性的檢查照跑，連寫規則這件事，也交給 Claude。」*
   * **推薦理由**: 用概率模型去武裝確定性編譯器與 Linter，奠定 AI 落地真諦。
2. **[04:31 - 05:04] 做到一半的遷移如何毀掉模型推理**
   * *「程式庫處在遷移到一半的狀態，身為模型，你可能就挑錯東西。」*
   * **推薦理由**: 將程式庫衛生提升至提示詞教材維度，為技術債治理提供硬核依據。

## STRUCTURE MAP | 全片架構結構圖
```text
┌───────────────────────────────────────
│ 1. 預防: Plan Mode (Shift+Tab x2) ──> 唯讀掃描 + 變更拓撲對齊
│ 2. 環境: 20% Better Engineering ──> 終結半遷移 + 純化教材
│ 3. 執行: 5x Git Worktrees ──> 子行程自測 + 攔截 find/sed 逃逸
│ 4. 固化: 試算表門檻 (3-4次) ──> @claude 生成 AST Lint ──> CI 阻斷
└───────────────────────────────────────
```

---

# Claude Code 作者已經大量用 AI 寫程式，那他怎麼驗證程式？｜Boris Cherny (Architectural Deep Dive)

## 前言/背景
當大語言模型具備工業級程式碼生成能力時，軟體工程吞吐量瓶頸已從「生碼延遲」轉移為「審查驗證頻寬」。Claude Code 創建者 Boris Cherny 展示了一套結合確定性編譯工具與前置規劃模式的高可靠工程體系。

## 章節詳細技術拆解

### 主題 1：前置驗證範式轉移（Plan Mode 與架構藍圖合約化）
AI 生成常見失控在於模型過早修改檔案，導致不可逆的架構偏離。Boris 核心準則是：**將審查精力 80% 投入動工前的計畫**。
* **Plan Mode 機制**：終端連按兩次 `Shift+Tab` 啟用。寫入鎖定，僅以唯讀工具分析依賴產出步驟。
* **一次性實作**：一旦對齊 Plan，Opus 4.5/4.6 可一次性生成無錯誤實作，省去後續偵錯開銷。

```bash
$ claude
# 按 [Shift + Tab] 兩次進入 Plan Mode
[PLAN MODE] > 規劃將認證從 Session 遷移至 JWT，列出受影響端點與步驟，禁止修改檔案。
```

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：以最小溝通代價消除偏差，杜絕廢棄程式碼。
* **劣勢與成本 (Cons & Overheads)**：前期溝通延遲微增，不適合微型修正。
* **選型建議**：跨多檔案或變更公開 API 時強制先跑 Plan Mode。

---

### 主題 2：確定性防線與動態規則生成（Spreadsheet 法則與 AST Lint）
LLM 的自回歸本質存在概率漂移，絕不可將程式碼品質單純寄託於 AI 自動審查。
* **試算表法則**：審查意見出現 3-4 次即轉為 AST 規則，以確定性靜態分析（Linter）約束下限。
* **動態 AST 規則生成**：PR 審查直接標記 `@claude 請替這個設計寫一條 ESLint 規則`，自動產出 AST 邏輯入 CI。

```typescript
// Claude 自動生成之 AST Lint 規則範例：禁止在 Repo 層拋出 HttpError
import { ESLintUtils } from '@typescript-eslint/utils';
export const rule = ESLintUtils.RuleCreator.withoutDocs({
  meta: { type: 'problem', messages: { noHttp: '禁止在 Repo 拋出 HttpError。' }, schema: [] },
  defaultOptions: [],
  create: (context) => ({
    ThrowStatement(node) {
      if (node.argument?.type === 'NewExpression' && node.argument.callee.name.includes('HttpError')) {
        context.report({ node, messageId: 'noHttp' });
      }
    },
  }),
});
```

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：架構品味固化為確定性程式碼，CI 攔截率 100%。
* **劣勢與成本 (Cons & Overheads)**：大量自訂規則需維護 AST 相容性。
* **選型建議**：5 人以上團隊或大型 Monorepo 強烈推薦。

---

### 主題 3：環境純化與多工執行防禦（Codebase Hygiene & Sandbox Defense）
程式庫既是資產，也是 AI 代理人的 In-Context Learning 教材；而多工執行則考驗系統沙盒與並行隔離。
* **半遷移陷阱與 20% 還債**：新舊架構並存使模型挑錯機率達 50%。Meta 20% 還債機制大幅提升推論命中率，模式化遷移交由 Claude 批次收尾。
* **Git Worktree 並行與防逃逸**：終端開 5 個分頁對應獨立工作樹，改自身時在子行程自測；針對 `find -exec` 與 `sed e` 實施保守白名單。

```bash
# Git Worktree 多 Agent 隔離環境建立
git worktree add ../agent-task-auth feature/auth-refactor
git worktree add ../agent-task-billing feature/stripe-webhook
```

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：極大化上下文信噪比與多工吞吐，阻斷命令注入風險。
* **劣勢與成本 (Cons & Overheads)**：磁碟開銷增加；工程師面臨切換過載。
* **選型建議**：適合大規模重構及高配開發工作站。

---

## 總結與結論
* **核心技術洞察 1：驗證左移至 Plan Mode**。在動工前確認意圖架構，以藍圖合約收斂模型隨機性。
* **核心技術洞察 2：用確定性工具收斂下限**。透過 `@claude` 將重複 Review 意圖沉澱為 AST 規則，杜絕語法反模式。
* **核心技術洞察 3：程式庫純淨度即 AI 上下文品質**。嚴格落實 100% 遷移收尾，為代理人打造高信噪比基底。

**Source URL:** https://www.youtube.com/watch?v=jmbnaZAkQvs
