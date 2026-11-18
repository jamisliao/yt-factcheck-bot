# YouTube Fact-Checking & XRay Cognitive Bot (agy CLI + Gemini High-Reasoning)

本專案使用 `agy CLI`（預設驅動 `gemini-3.8-flash-high`）對 YouTube 影片進行深度逐字稿解析、**XRay 認知壓縮**、**首席架構師技術拆解**、**全自動聯網事實求證**，並串接 **Subagent QC 審查**、**領域總結**、**ADHD 風格精選總結** 與 **Vercel / Cloudflare R2 雲端部署**。

---

## 🌟 系統亮點與全流程架構

1. **五階段端到端認知編排 (Master Orchestrator Pipeline)**：
   - **階段 1 & 2：逐字稿擷取與 XRay 旗艦深度拆解**：
     - 融合 Epiplexity 認知原理：三輪壓縮（骨架掃描、血肉解剖、靈魂提取）+ 餐巾紙極限壓縮（LaTeX 公式、一句話、純 ASCII 草圖）。
     - 首席架構師 Architectural Deep Dive：保留 50% 技術細節、關鍵代碼範例、架構權衡 (Trade-offs: Pros, Cons, 選型建議)。
     - ASR 同音字/術語校正 + 全聯網事實求證對照矩陣（【✅ 查證屬實】、【⚠️ 部分不符】、【❌ 內容有誤】、【❓ 尚無定論】）。
     - 嚴格雙重來源連結追蹤（YAML `source_url` + 文末 `**Source URL:**`）。
   - **階段 3：分領域深度總結 (Domain Summaries)**：
     - 自動按領域（如 `AI工程`, `Agent架構`, `AI研究`, `系統架構`, `商業策略`）聚合當日影片。
     - 產出符合 Obsidian 與 HTML 生成器嚴格規範的領域總結（核心洞察強制以 `### ` 開頭）。
   - **階段 4：Subagent QC 品質抽查管線**：
     - 🚨 **硬性約束**：一個 Subagent 最多審核 2 篇報告 (`Batch Size <= 2`)，嚴防上下文退化。
     - 6 大強制檢查清單：領域總結對應、重複內容檢查、圖片封面與純 ASCII 草圖開口檢查、標題黨去噪與繁體中文準確度、語系與骨架抽查 (50% 覆蓋率)、雙重 Source URL 紀錄。
   - **階段 5：ADHD 風格總結與 Top-6 必讀清單**：
     - 萃取 6 部最值得親自觀看的影片（附震撼金句與推薦理由）。
     - ADHD 專屬高衝擊格式【今天我一定要知道的五件事】：【一句話暴擊】、【反直覺真相】、【明天一開機能做什麼】。
   - **階段 6：雲端自動發布**：
     - 靜態 HTML 部署至 Vercel (帳號: `jamisliao@gmail.com`)。
     - 音訊同步至 Cloudflare R2 (帳號: `jamisliao.tool@gmail.com`)。
     - 嚴密前置防呆驗證（阻斷占位符、英文字元超標、破版格式）。
2. **無人值守多帳號自動輪替 (Account Rotation)**：
   - 遭遇 Google/Gemini 429 速率限制或配額用盡時，自動秒級切換 Keychain 帳號（`tool` ➔ `ai` ➔ `work`）並自動重試。

---

## 🚀 快速上手 (Quick Start)

### 1. 執行全自動端到端認知管線 (`--full-pipeline`)
```bash
python3 bot.py --video "https://www.youtube.com/watch?v=VIDEO_ID" --full-pipeline
```
*此指令將依序自動完成：逐字稿擷取 ➔ XRay 深度分析 ➔ 領域總結 ➔ Subagent QC 審查 ➔ ADHD 總結 ➔ 雲端部署驗證。*

### 2. 批次處理多個影片或播放清單
```bash
# 批次處理多個影片
python3 bot.py --video "https://youtu.be/04FAVmmLSGc" "https://youtu.be/2d_Sbm3TM5o" --full-pipeline

# 處理整份播放清單
python3 bot.py --playlist "https://www.youtube.com/playlist?list=PLAYLIST_ID" --full-pipeline
```

### 3. 分段獨立執行
```bash
# 僅生成分領域總結 (Domain Summaries):
python3 domain_summarizer.py reports/*.md

# 僅啟動 Subagent QC 審查 (單一代理最多 2 篇):
python3 qc_checker.py reports/*.md

# 僅生成 ADHD 風格 5 件大事與 Top-6 必讀清單:
python3 adhd_synthesizer.py reports/*.md
```

### 4. 使用官方 Google API (YouTube Data API v3 + API Key)
使用 Google 官方標準 API 抓取播放清單與影片資料（零 Cookie、穩定合規、速度最快）：
```bash
# 方式 A：透過參數傳入 API Key
python3 bot.py --playlist "https://www.youtube.com/playlist?list=PLAYLIST_ID" --api-key "AIzaSy..." --full-pipeline

# 方式 B：設定環境變數 (免每次輸入)
export YOUTUBE_API_KEY="AIzaSy..."
python3 bot.py --playlist "https://www.youtube.com/playlist?list=PLAYLIST_ID" --full-pipeline

# 自動增量同步已追蹤的清單 (僅處理新加入影片)
python3 bot.py --sync --api-key "AIzaSy..." --full-pipeline
```
> 💡 **收藏清單權限須知**：Google YouTube Data API 規範中，API Key 僅能存取「公開 (Public)」與「不公開 (Unlisted)」清單。若清單為個人收藏，**請至 YouTube 將該清單隱私設為『不公開 (Unlisted)』**，即可完美透過官方 API 免費高速擷取（每日 10,000 units 額度非常充沛）！

### 5. 存取私人收藏清單 / 喜歡的影片 (Edge Cookies 支援)
```bash
# 直接讀取 Edge 瀏覽器 Cookies (存取私人或 liked videos)
python3 bot.py --playlist "https://www.youtube.com/playlist?list=LL" --browser edge --limit 5
```

---

## 📋 參數一覽表

| 參數 | 說明 | 預設值 |
|---|---|---|
| `--video` | 一或多個 YouTube 影片網址或 ID | 無 |
| `--playlist` | YouTube 播放清單或頻道網址 | 無 |
| `--sync` | 自動掃描已註冊清單，僅增量分析新加入之影片 | `False` |
| `--add-playlist` | 將指定播放清單加入自動追蹤清單 (`playlists.json`) | 無 |
| `--api-key` | Google YouTube Data API v3 專用金鑰 (支援 `YOUTUBE_API_KEY`) | 無 |
| `--full-pipeline` | 執行端到端管線 (XRay + 領域總結 + QC + ADHD + 發布) | `False` |
| `--xray` | 使用 XRay 認知壓縮與首席架構師深度技術拆解骨架 | `True` |
| `--domain-summary` | 自動生成各領域深度總結 | `False` |
| `--qc` | 啟動 Subagent QC 品質驗證 (單代理 <= 2 篇) | `False` |
| `--adhd-summary` | 生成 Top-6 必讀與 ADHD 五大焦點 | `False` |
| `--publish` | 雲端部署至 Vercel 與 Cloudflare R2 | `False` |
| `--model` | 使用之 AI 模型 | `gemini-3.8-flash-high` |
| `--effort` | 思考/推理權重 (`low`, `medium`, `high`, `max`) | `high` |
| `--account` | 執行分析時的 Keychain 帳號別名 | `tool` |
| `--restore-account` | 執行完畢後自動復原的 Keychain 帳號別名 | `ai` |
| `--vercel-account` | Vercel 部署目標帳號 | `jamisliao@gmail.com` |
| `--cf-account` | Cloudflare R2 目標帳號 | `jamisliao.tool@gmail.com` |

---

## 📁 專案結構
```text
yt-factcheck-bot/
├── bot.py                  # CLI 入口與參數解析
├── orchestrator.py         # 端到端五階段編排核心 (Master Orchestrator)
├── fact_checker.py         # agy CLI 驅動核心、XRay 骨架與事實求證 Prompt 引擎
├── domain_summarizer.py    # 分領域深度總結生成模組 (相容 Obsidian 規範)
├── qc_checker.py           # Subagent QC 品質保證管線 (單一代理最多 2 篇)
├── adhd_synthesizer.py     # Top-6 必讀清單與 ADHD 風格 5 件大事提煉模組
├── publisher.py            # Vercel 與 Cloudflare R2 雲端部署防呆模組
├── yt_fetcher.py           # YouTube 清單與影片中繼資料擷取
├── yt_transcriber.py       # 逐字稿與時間戳格式化 (含 Apple Silicon mlx-whisper)
├── account_manager.py      # macOS Keychain 多帳號無感輪替管理
├── history.json            # 已處理影片快取紀錄
└── reports/                # 產出之 XRay 分析報告與領域總結
    ├── 領域總結/           # 各領域總結 Markdown
    └── QC_AUDIT_REPORT_*.md # QC 審查報告
```
