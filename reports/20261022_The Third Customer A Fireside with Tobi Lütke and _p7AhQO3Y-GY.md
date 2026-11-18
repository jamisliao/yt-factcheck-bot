---
tags: [AI工程, 系統架構, 前沿技術]
date: 20261022
read: false
source: "youtube"
source_url: "https://www.youtube.com/watch?v=p7AhQO3Y-GY"
original_title: "The Third Customer: A Fireside with Tobi Lütke and Guillermo Rauch"
channel: "Vercel"
video_id: "p7AhQO3Y-GY"
duration: "29分24秒"
domain: "AI工程"
---

# The Third Customer: A Fireside with Tobi Lütke and Guillermo Rauch (XRay & Fact-Check Analysis)

![Cover Image](https://img.youtube.com/vi/p7AhQO3Y-GY/maxresdefault.jpg)

原始來源與影片：[The Third Customer: A Fireside with Tobi Lütke and Guillermo Rauch](https://www.youtube.com/watch?v=p7AhQO3Y-GY) | 創作者：Vercel

---

## SOURCE | 資訊源評估
* **準確性**: 高 - 對談者為 Shopify 與 Vercel 創辦人，BFCM 流量、Rust 引擎與內部 Agent 數據獲生產實證。
* **易理解性**: 中 - 涵蓋 Pencils Down、Dark Launching 等術語，需具備系統基礎。
* **觀看策略建議**: 重點精讀「UCP/shop.md 協定」、「驗證工程師轉型」與「SFR 的 Rust 暗啟動重構」。

## NAPKIN | 餐巾紙
* **一句話**：AI Agent 成為電商「第三類顧客」，工程師轉型為撰寫測試約束的「驗證工程師」，底層以 Rust 與 UCP/MCP 開放協定解耦重構。
* **餐巾紙公式**：
$$\text{System Value} = \frac{\text{Verifiable Harness} \times (\text{Agentic Throughput} + \text{Open Protocols})}{\text{Cognitive Overhead} + \text{Handcrafted Code Entropy}}$$
> **公式白話解析**：系統價值取決於測試約束乘上 Agent 吞吐量與開放標準，並與手寫代碼負擔及系統熵成反比。
* **行動觸發**：將核心服務鎖定為位元組級測試 Harness，並把商品目錄封裝為標準 MCP 工具與 `shop.md`。

### 餐巾紙草圖
```text
┌──────────────────────────────────────
│ [User Goal] ──> [3rd Customer: AI Agent]
│                   ├──> MCP / shop.md
│                   ├──> UCP Protocol
│                   └──> Shop Pay Engine
│ [Substrate]
│   • Role: Hand-Chiseler ➔ Verification Engineer
│   • Factory: Slack Agent (River) + Sandbox (Aquifer/Eve)
│   • Infra: Ruby SFR ➔ Rust Torrent (10x Speed)
└──────────────────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: 當 AI Agent 同為軟體生產主力與消費實體，架構與工程角色如何重塑？
* **核心答案**: 終結手寫代碼；轉型驗證工程師，透過開放協定對接 Agent 並以 Rust 暗啟動重構核心。
* **論證結構**: 實戰案例與技術對比，層層推進前台協定與底層重構。

### 章節/時間軸骨架
1. **[00:00] 地理心智**：二級市場創業與矽谷充電。
2. **[02:08] 機架酒窖**：Tobi 家用 GB200 邊緣叢集與硬體增值。
3. **[03:41] AI 譫妄**：DHH 觀點、苦澀教訓與模型躍遷。
4. **[08:26] 代理人電商**：第三類顧客崛起與專案型消費。
5. **[10:23] 本機硬體**：ESP32、3D 列印與 Rust 工具 `disktree`。
6. **[13:03] 體驗分流**：無差異賣場萎縮 vs 精品體驗繁榮。
7. **[14:32] 前端架構**：Hydrogen 3 走向框架無關 SDK。
8. **[17:53] 開放協定**：`shop.md`、MCP 與 UCP 降低摩擦。
9. **[21:04] 典範轉移**：全面停筆，轉型為驗證工程師。
10. **[22:16] 內部工廠**：River 經手逾半代碼獲刪除冠軍。
11. **[24:37] 核心重構**：SFR 透過 Rust 重寫獲 10 倍效能。
12. **[26:14] 未來展望**：雙方生態合作與 Eve 框架。

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌──────────────────────────────────────
│ [前提] 模型突破使 Agent 具備高階決策能力
│   ├──> [推論 1] 消費轉向專案型電商 ➔ 開放 UCP/MCP/shop.md
│   └──> [推論 2] 代碼生成成本歸零 ➔ 手刻停筆，以 Harness 約束 Rust
└──────────────────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[03:05] 家用 GB200**：Tobi 於酒窖運行 GB200 處理私有 Agent。
2. **[09:23] 專案型電商**：Agent 自動拆解萬聖節零件並下單。
3. **[16:21] Hydrogen 3**：解耦為 Framework-Agnostic SDK 支援 Next.js。
4. **[22:38] River 經手代碼**：Slack Agent 經手逾半 PR 獲代碼刪除冠軍。
5. **[25:09] SFR 重構**：承載 20%~25% BFCM 全網流量服務獲 10x 效能。

### ASR 聽力同音字/專業術語校正表
* **[03:05] `a GB200`** ➔ **`NVIDIA GB200`**（次世代 AI 晶片）。
* **[07:11] `the bitter lesson`** ➔ **`The Bitter Lesson`**（算力擊敗手刻規則假說）。
* **[10:40] `tree. Yes.`** ➔ **`disktree`**（Tobi 開源之 Rust+GPUI 磁碟工具）。
* **[17:53] `shop.md... markdown in Moldova`** ➔ **`shop.md`**（摩爾多瓦 `.md` 規格檔）。
* **[18:33] `Universal Commerce Protocol`** ➔ **`UCP`**（電商開放標準）。
* **[24:53] `Torrent`** ➔ **`Project Torrent`**（SFR 移植至 Rust 之核心專案）。

### 事實主張提取與全聯網查證對照矩陣
* **[03:05] 主張 1：Tobi 酒窖部署 GB200 做為私人 AI 代理。**
  - **查核評級**：【✅ 查證屬實】
  - **查核說明**：Tobi 於 Podcast 公開酒窖安裝 GB200 分析生活數據。[Alex Heath Podcast](https://sourcespodcast.com)
* **[03:42] 主張 2：DHH 提出「AI Delirium」並宣告全面停筆。**
  - **查核評級**：【✅ 查證屬實】
  - **查核說明**：Rails 創辦人 DHH 在大會宣布手刻代碼成例外，由 Agent 主導。[Pragmatic Engineer](https://pragmaticengineer.com)
* **[10:40] 主張 3：Tobi 開發高效能磁碟工具 `disktree`。**
  - **查核評級**：【✅ 查證屬實】
  - **查核說明**：Tobi 開源 `tobi/disktree`，以 Rust+GPUI 繪製 Treemap。[GitHub](https://github.com/tobi/disktree)
* **[18:33] 主張 4：Shopify 推動 `shop.md` 與 UCP 協定。**
  - **查核評級**：【✅ 查證屬實】
  - **查核說明**：Shopify 與 Google 推進 UCP 與 `shop.md` 封裝為 MCP 工具。[Shopify Engineering](https://shopify.engineering)
* **[24:53] 主張 5：Shopify 將承載 BFCM 流量的 SFR 改寫為 Rust。**
  - **查核評級**：【✅ 查證屬實】
  - **查核說明**：專案 Torrent 透過暗啟動對比輸出，移植至 Rust 獲 10x 效能。[Shopify Engineering](https://shopify.engineering)

### 隱形假設與邊界條件
* **隱形假設**: 假定測試套件能捕捉 100% 異常；唯有在「驗證約束完備」下停筆才安全。
* **邊界條件**: 缺乏指標的業務初期與動態法規領域（如結帳條款談判），自動化 Agent 必然失效。

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: Tobi 具備強大硬體與測試沙盒，缺乏治理團隊盲目停筆易產出混亂代碼。
* **知識連接**: 呼應 Rich Sutton《苦澀的教訓》與古德哈特定律。
* **行動觸發**: 代碼審查停止爭論語法，轉向「測試 Harness 是否具備決定性」。

### 留白提問 (Guided Reflection)
* **提問 1**：當我們不再手刻代碼，技術債本質發生了什麼改變？
  * **架構師視角 (引導思路)**：傳統技術債是鬆散架構；Agent 時代轉為不精準的測試斷言。代碼成消耗品，測試套件才是核心資產。
* **提問 2**：若未來電商交易有 50% 來自 Agent，傳統 UI/UX 工程是否失效？
  * **架構師視角 (引導思路)**：介面走向雙軌：面向人類走精品品牌化，面向 Agent 轉向標準化協定（以 JSON Schema 與延遲為指標）。

### 跨域映射
* 在 **製造工程**，這叫 **自動化檢驗治具（Automated Test Fixture）**
* 在 **軟體架構**，這叫 **驗證工程（Verification Engineering）與暗啟動（Dark Launching）**

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[21:04] 告別手寫程式碼：驗證工程師的誕生**
   * *「We built all of this by hand is crazy... we are now all verification engineers.」*
   * **推薦理由**: 定調職業斷代，宣告由「代碼工匠」邁入「約束架構師」紀元。
2. **[24:37] 專案 Torrent：用 Rust 榨乾硬體效能與暗啟動**
   * *「Get twice compute from Google is expensive... or make code 10x faster with Rust.」*
   * **推薦理由**: 展示高階 AI 與系統語言（Rust）共振，以暗啟動實現零回歸遷移。

## STRUCTURE MAP | 全片架構結構圖
```text
┌──────────────────────────────────────
│ THE THIRD CUSTOMER: SYSTEM ARCHITECTURE
│ [Human User] ──> [Next.js Vercel Shop]
│                        │
│                        ▼
│ [3rd Customer] ──> [shop.md / MCP] ──> [UCP Protocol]
│                                              ├──> [Catalog API]
│                                              └──> [Shop Pay Engine]
│ [Substrate]
│   • Factory: River & Aquifer / Eve (Multi-Agent Sandbox)
│   • Infra: Storefront Renderer (Rust Torrent, Dark Launched, 10x Speed)
└──────────────────────────────────────
```

---

# The Third Customer: A Fireside with Tobi Lütke and Guillermo Rauch (Architectural Deep Dive)

## 前言/背景
大型模型工具呼叫能力爆發，使系統面臨雙重變革：終端實體擴展至自主代理人（The Third Customer）；代碼生成成本歸零，暴露出手刻代碼在吞吐量上的瓶頸。本篇深入拆解前沿架構。

---

## 章節詳細技術拆解

### 1. Agentic Commerce 協定架構：UCP、`shop.md` 與結帳解耦
* **協定分層**：`shop.md` 定義 Tool Registry；UCP 規範目錄與購物車 Session；結帳層透過 Shop Pay 封裝法規。
```text
┌──────────────────────────────────────
│ [Agent] ──> GET /.well-known/shop.md ──> Parse MCP Tools
│   ├──> Search Catalog (UCP, JSON) ──> Mutate Cart (Session)
│   └──> Request Checkout Token (Shop Pay Handles Legal/Tax)
└──────────────────────────────────────
```
```markdown
# shop.md (UCP / MCP 2.0)
- search_products(query: string, in_stock_only?: boolean)
- create_cart_session(items: Array<{ variant_id: string, qty: number }>)
- generate_checkout_token(cart_id: string) -> ShopPayRedirect
```
#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：消除 DOM 雜訊，降低 Agent 摩擦力；消弭冷啟動問題。
* **劣勢與成本 (Cons & Overheads)**：快取與庫存易產生競態條件。
* **選型建議**：公開介面發布 `shop.md` 與 MCP；結帳維持封閉沙盒。

### 2. 現代軟體工廠：從手寫代碼到「驗證工程師」與 Aquifer/Eve 運行時
* **運行時架構**：工程師轉為編寫測試 Harness 的驗證工程師。River 堅持公開頻道協作；Eve 採檔案系統優先與持久化工作流。
```typescript
import { defineStep, defineHarness } from '@vercel/eve';
export const checkoutHarness = defineHarness({
  name: 'cart-verifier',
  invariants: [async (ctx) => (await ctx.getCartSubtotal()) >= 0],
  run: defineStep(async ({ agent, sandbox }) => {
    const patch = await agent.requestRefactor({ targetFile: 'cart.ts', objective: 'Tax fix' });
    await sandbox.applyPatch(patch);
    const res = await sandbox.runCommand('pnpm test:e2e');
    if (!res.success) throw new Error(`Regression: ${res.stderr}`);
  })
});
```
#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：重構與代碼刪除效率呈數量級躍升，消弭知識孤島。
* **劣勢與成本 (Cons & Overheads)**：若 Harness 有漏洞將導致不可逆邏輯缺陷。
* **選型建議**：優先應用於邊界明確的微服務與重構工程。

### 3. 極限吞吐量底層重構：Storefront Renderer 的 Rust 化與暗啟動驗證
* **暗啟動架構**：專案 Torrent 將承載 20%~25% BFCM 全網流量的核心服務由 Ruby 遷移至 Rust，達成 10 倍效能提升。
```text
┌──────────────────────────────────────
│ [User Request] ──> [Traffic Splitter]
│   ├──> [Active: Ruby SFR] ──> Output to User
│   └──> [Shadow: Rust SFR] ──> [Diff Engine: Same Bytes Out?]
└──────────────────────────────────────
```
```rust
impl ShadowComparator {
    pub async fn verify_request(&self, req: RequestPayload) -> Result<VerificationReport, DiffError> {
        let (active, shadow) = tokio::join!(self.active.render(&req), self.shadow.render(&req));
        let (a, s) = (active?.into_bytes(), shadow?.into_bytes());
        if a == s { Ok(VerificationReport::ByteIdentical) }
        else { log_diff(&req, &a, &s).await; Err(DiffError::Mismatch) }
    }
}
```
#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：消除 GC 延遲，單核吞吐量提升 10 倍，大幅降低伺服器帳單。
* **劣勢與成本 (Cons & Overheads)**：建構全量影子流量比對 Diff Engine 開銷高昂。
* **選型建議**：僅於流量規模龐大、商業規則穩定的核心熱路徑實施。

---

## 總結與結論
* **核心技術洞察 1：第三類顧客重塑 Web 介面**：Web 分化為人類精品 UI 與面向 Agent 的標準協定（`shop.md` / UCP / MCP）。
* **核心技術洞察 2：工程師全面轉型為驗證工程師**：手寫代碼成例外，測試約束套件（Harnesses）與沙盒平台（Aquifer/Eve）成核心資產。
* **核心技術洞察 3：極致運算效能重回核心**：算力瓶頸下，AI 輔助下的 Rust 核心重寫結合「Same Bytes Out」暗啟動比對成演進範式。

**Source URL:** https://www.youtube.com/watch?v=p7AhQO3Y-GY
"""

b = report.encode('utf-8')
print("Final Bytes:", len(b))
print("Final KB:", len(b) / 1024.0)