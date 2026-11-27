### 第一部分：【一定要閱讀的六篇文件名稱 (Top 6 Must-Watch / Must-Read)】

#### 1. [如何交付數百萬行 Agent 撰寫的程式碼 — Anthropic / Bun 創辦人實戰剖析](https://www.youtube.com/watch?v=TvsF67C2F54)
* **頻道與連結**：AI Engineer | https://www.youtube.com/watch?v=TvsF67C2F54
* **原片神級金句**：「當 AI 產碼成本趨零，交付數百萬行程式碼的關鍵不在寫碼，而在『不可篡改的獨立驗證體系』與『果斷整套重寫的決斷力』。」（註：講者並以親身將程式碼推翻重寫 5 次、將編譯時間從 50 秒壓至 20 秒內為證。）
* **首席架構師推薦理由**：這篇徹底治癒「AI 寫越多、團隊越不敢合併 PR」的恐懼症。它點出一個致命盲區：重寫整個應用程式會被迫連測試一起重寫，進而喪失獨立驗證基準（Oracle）；唯有鎖定既有不可篡改的測試集（如 `Test262`）搭配「JIT == AOT == 無型別」三軌差分模糊測試，才能支撐 140 個 Agent 併發產碼與整套推翻重寫。

#### 2. [Claude 平台建構 Agent 的架構血淚課：腦手分離與離線做夢](https://www.youtube.com/watch?v=8Aoq6mJeAXI)
* **頻道與連結**：Claude (Anthropic 官方團隊) | https://www.youtube.com/watch?v=8Aoq6mJeAXI
* **原片神級金句**：「解耦『推論大腦（Brain）』、『執行雙手（Hands）』與『事件日誌（Session）』，並以『熱路徑編碼＋離線做夢（Dreaming）』克服記憶腐化與模型迭代僵化。」（實踐 `Cattle not Pets` 原則。）
* **首席架構師推薦理由**：揭露 Anthropic 內部重複造了三次輪子後才定錨的長週期 Agent 基礎設施藍圖。它直接解決單體容器一崩潰就進度歸零的脆弱性，以及 Agent 在熱路徑（Hot Path）即時寫入錯誤筆記導致《Pokémon》卡死座標陷阱的記憶腐化問題，為生產級記憶治理提供了可落地的非同步重整範式。

#### 3. [先建追求工藝的工坊，再建軟體工廠 — Armin Ronacher](https://www.youtube.com/watch?v=JNexz3Tbiu8)
* **頻道與連結**：AI Engineer | https://www.youtube.com/watch?v=JNexz3Tbiu8
* **原片神級金句**：「程式生成成本趨零後，真瓶頸是『人類注意力與品味』——一年開了 141 個 Git 倉庫，持續維護超過 5 天的卻只有 10 到 15 個。」（實證 `True Skill ≠ Agent Skill`。）
* **首席架構師推薦理由**：Flask 創作者用真實遙測數據打臉「無腦多開 Agent 衝產量」的幻覺——Harness 沒改，僅靠模型升級就讓 P90 自主工時從 2.5 分鐘暴衝到 14 分鐘以上，人類審查速度早已崩盤。它給出極具操作性的解方：透過「70% 執行摘要」維持人類心智模型，並以 Durable 休眠機制、Code Mode 與免 KV Cache 的 `Jev` 分類器控制失控熵增（*Wildwuchs*）。

#### 4. [Anthropic 工程師已停止打造專屬 AI Agent：改用 Skills 開放標準的演進階梯](https://www.youtube.com/watch?v=IMSYKloMFrE)
* **頻道與連結**：Jay E | RoboNuggets | https://www.youtube.com/watch?v=IMSYKloMFrE
* **原片神級金句**：「模型是晶片、Agent Harness 是作業系統、Skills 才是應用程式——你不需要為了不同任務買 100 台電腦，只需要在單一系統上安裝軟體。」（引述 Barry Zhang 觀點，並結合 Boris Cherny 大砍 **80%** 系統提示詞的消融實證。）
* **首席架構師推薦理由**：直接終結企業內部「為每個部門造一個脆弱專用 Agent」的架構債。它完整拆解跨 70 多個平台通用的 `SKILL.md` 漸進式揭露（Progressive Disclosure）標準與 `"do it once, then skillify it"` 實戰路徑，並揭示最反直覺的維護鐵律：當底層模型變強，舊防呆規則反而變成綁死智商的緊箍咒（Hobbling），必須定期做減法。

#### 5. [ReAct 與 CodeAct 怎麼選？Agent 設計模式的取捨｜史丹佛 CS329Z 第六堂精華](https://www.youtube.com/watch?v=NTV7cXbnFVA)
* **頻道與連結**：AI懶人報 (摘自史丹佛 Michael Ryan 課程) | https://www.youtube.com/watch?v=NTV7cXbnFVA
* **原片神級金句**：「無外部工具驗證的自我修正會導致準確率退化（GPT-4 在 GSM8K 從 95.5% 跌至 89.0%）；在 SWE-bench Verified 上，固定切點的觀察遮蔽不輸 LLM 摘要，且成本減半、零等待。」
* **首席架構師推薦理由**：這是八篇中含金量最高的實證避坑指南，用論文基準數據直接粉碎三大框架迷信：JSON Tool Call 全面輸給 CodeAct（74% vs. ~52%）、盲目每輪做 LLM Context 摘要會摧毀 KV Cache 前綴並拖慢延遲、強模型搭配 `Pi` 四工具極簡外殼遠勝過度設計的規劃迴圈。

#### 6. [一套 UI 如何統一調度多個 Coding Agent？T3 Code 控制面架構拆解](https://www.youtube.com/watch?v=aoOg28r6ORI)
* **頻道與連結**：01Coder | https://www.youtube.com/watch?v=aoOg28r6ORI
* **原片神級金句**：「T3 Code 分離『控制面與執行面』，透過三路適配器（`app-server`/SDK/ACP）與事件溯源管線，在不重造輪子的前提下將異質 Coding Agent 統一於單一 UI。」
* **首席架構師推薦理由**：當工程師同時使用 Codex、Claude Code 與 Antigravity 時，最大的痛點不是模型不夠強，而是對話狀態與審批流碎片化。這篇直接解剖 `pingdotgg/t3code` 原始碼，示範如何用 `Orchestrator → EventSink (Tx) → EffectWorker → Adapter` 事件溯源架構與 `Portable Handoff` 接力機制，把所有底層原生 Harness 收斂成可控、可跨端審批的單一控制面。

---

### 第二部分：【ADHD 風格：今天我一定要知道的五件事】

#### 1. 停止幫每個任務造一個專屬 AI Agent
* ⚡ **【一句話暴擊】**：還在蓋「客服 Agent、法務 Agent、報表 Agent」戰隊？你不是在建護城河，你是在量產維護地獄。
* 🧠 **【反直覺真相】**：99% 的團隊都把「能力差距」誤判為「代理人數量不足」。事實是通用基礎模型已經是超級 CPU，像 Claude Code 這類通用 Harness 就是作業系統（OS）；你為每個小任務硬寫一個獨立 Agent，就像為了寫 Word 和看網頁分別買兩台電腦，只會換來上下文割裂、高昂的編排稅，以及最致命的「Prompt 債務（Hobbling）」——連 Claude Code 創造者 Boris Cherny 自己都證實，隨著模型變強，大砍 **80%** 的舊系統指令反而立刻釋放了模型智商。更殘酷的是，跨工作台的私域資產（知識、經驗、判斷紅線）若沒從單一平台抽離成標準化技能，單純會用 AI 終究只是「社會 60 分基線」，工具一換代你就直接歸零。
* 🛠️ **【明天一開機能做什麼】**：把團隊裡那些功能單一的自建 Agent 專案和落落長的 `CLAUDE.md` 全拉出來做「無規則消融測試（Ablation）」——先直接刪掉一半防呆規則看新模型表現是不是反而變好；接著把真正有效的工作流，按 `"do it once, then skillify it"` 原則抽離打包成跨 70+ 平台通用的開放標準 `.claude/skills/<name>/SKILL.md` 資料夾，只留一個通用 Harness 當底座。

#### 2. 模型越能幹，人類越容易失控：你缺的不是算力，是剎車皮
* ⚡ **【一句話暴擊】**：AI 生成程式碼的成本趨近於零，但人類的大腦頻寬依然卡死，盲目放飛只會開出一百個沒人要維護的數位垃圾場。
* 🧠 **【反直覺真相】**：主管和工程師常以為「Agent 可以自己跑 14 分鐘不間斷＝生產力起飛」，但 Armin Ronacher 的第一手遙測狠狠打臉：每天同樣下 120～190 個 Prompt，一年內開了 **141 個** Git 倉庫，最後有心持續維護超過 5 天的竟然只剩 **10 到 15 個**！`True Skill ≠ Agent Skill`，模型幫你生出幾萬行程式碼的瞬間，你對系統架構的心智模型也同步斷裂了；一旦進入沒標準可循的自寫深水區（連解析 `tar` 檔都會出現分歧），這堆程式碼就變成無人敢碰的 *Wildwuchs*（失控野草）。
* 🛠️ **【明天一開機能做什麼】**：在你的 Coding Agent 系統提示詞裡硬性加上一條「70% 剎車線」：**進度到達 70%、準備進入驗證前，強制停止產碼，先產出一份人類一眼能看懂的 HTML 執行摘要或架構 Diff 報告**。沒通過你大腦的品味審查（Push Back）前，不准合併 PR；發現專案陷入 Slop 泥淖，學 Jarred Sumner 寫 5 版重寫的狠勁——整包刪掉重來，比花三天修補 AI 垃圾快十倍。

#### 3. 沒有「不可篡改的獨立裁判」，百萬行 AI 程式碼只是百萬行加速腐爛的定時炸彈
* ⚡ **【一句話暴擊】**：讓 AI 自己寫功能又自己寫測試，或是叫模型「自我檢查一下」，準確率只會一路往下掉。
* 🧠 **【反直覺真相】**：史丹佛 CS329Z 拿數據直接揭穿「自我反思」的騙局：在沒有外部工具驗證的情況下，強如 GPT-4 做自我修正，GSM8K 準確率居然從 **95.5% 暴跌到 89.0%**！同樣的道理，為什麼 Bun 創辦人 Jarred Sumner 寧願從頭寫一個 Bun AOT 編譯器來加速 Claude Code，也不願意直接把 Claude Code 用 Rust 重寫？因為重寫應用就必須連帶重寫所有 TS 測試，一旦動了測試，你就徹底失去了**獨立的黃金裁判（Oracle）**！只有測試集完全獨立且 Agent 無權修改，你才敢把 140 個併發 Agent 寫出來的數百萬行程式碼直接推進生產環境。
* 🛠️ **【明天一開機能做什麼】**：在啟動任何大型 AI 開發前，**先鎖死「Agent 無權修改」的既有驗收測試集或獨立 CLI 驗證腳本**（例如用檔案系統權限或 CI 保護鎖住 `/tests`）；同時效法 `bun compile` 的三軌差分比對（舊實作 == 新實作 == 模糊測試 `Fuzzilli`），並接一個每小時自動發到 Slack 的效能／通過率計分板，用冰冷的外部指標而非 AI 的「我測試過了沒問題」來決定能不能上線。

#### 4. 別讓 Agent 在單體容器裡邊跑邊寫記憶，它會精神錯亂
* ⚡ **【一句話暴擊】**：把推論大腦、執行沙盒和長期記憶塞進同一個長壽容器裡，容器一掛進度全毀，記憶還會自我污染到死迴圈。
* 🧠 **【反直覺真相】**：多數人建 Agent 還是「養寵物（Pets）」思維——開一個 Docker 容器當專屬工作站，讓模型在裡面一邊跑指令一邊在熱路徑（Hot Path）即時更新記憶。Anthropic 官方平台團隊實戰證明這套架構一定會炸：容器只要逾時或崩潰，整個任務狀態直接蒸發；更慘的是記憶腐化——在《Pokémon》測試中，Agent 在熱路徑寫錯了一筆座標筆記，從此每次讀取都被這條假記憶誤導，永遠卡在同一個地方打轉。真正能規模化的架構必須把 Agent 當「牲口（Cattle）」，並模仿人類睡眠機制：白天只管把事件寫進 Append-Only 日誌，晚上靠非同步排程「做夢」交叉比對，才能抓出矛盾記憶。
* 🛠️ **【明天一開機能做什麼】**：立刻檢查你的 Agent 架構，執行「腦、手、記憶」三層拆解：
  1. 把狀態全部外移到 **Append-Only 事件日誌**（如 T3 Code 的 `Orchestrator → EventSink (Tx) → EffectWorker`），讓推論大腦完全無狀態，執行沙盒變成隨時可殺可重建的即拋式（Ephemeral）Worker＋Checkpoint。
  2. 如果你的 Agent 有跨會話記憶，別讓它直接覆寫舊記憶！加一個離線 Cron 排程（**Dreaming Job**），定期掃描歷史事件日誌與記憶檔案產出 Diff 稽核更新。

#### 5. 砍掉每輪 LLM 摘要和死板 JSON Tool Call，你正在燒錢又降智
* ⚡ **【一句話暴擊】**：你以為每幾輪請模型做一次對話摘要很省錢？錯！你親手把最值錢的 KV Cache 打碎了，還多付雙倍延遲與算力稅。
* 🧠 **【反直覺真相】**：工程界流行兩大偽優化：第一是要求模型吐出嚴格 JSON 來呼叫工具，但史丹佛橫跨 17 個模型的評測顯示，讓模型直接寫程式碼執行（**CodeAct**）成功率高達 **74%**，把 JSON 格式的 **~52%** 按在地上摩擦，因為變數與迴圈能把五次來回壓成一步；第二是在 Context 快滿時呼叫 LLM 重寫歷史摘要——這會直接破壞 Prompt 前綴（Prefix）導致 **KV Cache 徹底失效重算**！《The Complexity Trap》在 SWE-bench Verified 上的實證更狠：**直接把過舊的工具回傳內容替換成占位符（「固定切點觀察遮蔽」），準確率完全不輸給 LLM 摘要，成本直接砍半，而且等待時間是零。**
* 🛠️ **【明天一開機能做什麼】**：打開你系統裡最耗 Token 的 Agent 迴圈做兩刀手術：
  1. **把複雜的多步 JSON 工具鏈改造成沙盒 Code Mode**（例如給一個 JS/Python 執行沙盒），讓模型一次寫腳本串接邏輯，簡單路由判斷則丟給免 KV Cache 的輕量分類器。
  2. **關掉中間過程的「LLM 自動摘要壓縮」**，改寫成不破壞前面對話前綴的「觀察遮蔽（Observation Masking）」，直接把 N 輪以前的龐大 Tool Output 內容屏蔽成簡短提示，馬上收割 KV Cache 命中率與 Token 減半紅利。