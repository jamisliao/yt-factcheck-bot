# YouTube Fact-Checking Bot (agy CLI + Gemini High-Reasoning)

本專案使用 `agy CLI`（預設驅動 `gemini-3.8-flash-high` / `gemini-4-argon`）對 YouTube 影片進行深度逐字稿解析與**全自動聯網事實求證**，並產出智庫等級的事實查核對照報告。

---

## 🌟 系統亮點

1. **自動化擷取**：支援單一影片、YouTube 播放清單（Playlist）或頻道解析。
2. **多語系逐字稿**：優先擷取繁體中文、中文、英文創作者字幕；若無則自動取得高準確度 ASR 自動字幕。
3. **全網深度交叉求證**：
   - 自動提取客觀事實宣稱（數據、研究報告、政策法規、歷史事件、科學觀點）。
   - 過濾個人主觀審美與情緒抒發。
   - 主動調用 Google Web Search 檢索第一手權威文獻、官方統計與學術論文進行交叉求證。
   - 標註四大查核評級：【✅ 查證屬實】、【⚠️ 部分不符 / 缺乏脈絡】、【❌ 內容有誤 / 假訊息】、【❓ 尚無定論】。
4. **無人值守多帳號自動輪替 (Account Rotation)**：
   - 遭遇 Google/Gemini 429 速率限制或配額用盡時，自動秒級切換 Keychain 帳號（`tool` ➔ `ai` ➔ `work`）並自動重試。
5. **智庫級報告產出**：
   - 自動儲存於 `./reports/` 目錄。
   - 包含執行摘要、論點邏輯架構圖（Mermaid）、事實查核對照矩陣、分析師認知偏差洞察與一覽表。

---

## 🚀 快速上手 (Quick Start)

### 1. 查核單一 YouTube 影片
```bash
python3 bot.py --video "https://www.youtube.com/watch?v=VIDEO_ID"
```

### 2. 查核整個 YouTube 播放清單（自動跳過已處理影片）
```bash
python3 bot.py --playlist "https://www.youtube.com/playlist?list=PLAYLIST_ID"
```

### 3. 指定模型與推理權重 (可選)
```bash
# 使用 Gemini 3.8 Flash + High Reasoning (預設推薦):
python3 bot.py --video "..." --model gemini-3.8-flash-high --effort high

# 使用 Gemini 4 Argon + Medium Reasoning:
python3 bot.py --video "..." --model gemini-4-argon --effort medium
```

### 4. 指定工作帳號與自動復原 (可選)
```bash
# 預設行為：分析時切換到 tool 執行，完成後自動復原切回 ai
python3 bot.py --video "..."

# 自訂執行帳號與復原帳號：
python3 bot.py --video "..." --account tool --restore-account ai

# 不自動復原（維持分析時所使用的帳號）：
python3 bot.py --video "..." --account tool --restore-account none
```

### 5. 存取私人收藏清單 / 喜歡的影片 (Edge Cookies 支援)
若欲分析您在 YouTube 上的「私人收藏清單」、「喜歡的影片 (`list=LL`)」或「稍後觀看 (`list=WL`)」：
```bash
# 方法 1：直接讀取 Edge 瀏覽器登入狀態 (需開啟 Full Disk Access 權限)
python3 bot.py --playlist "https://www.youtube.com/playlist?list=LL" --browser edge --limit 5

# 方法 2：使用瀏覽器擴充套件匯出的 cookies.txt
python3 bot.py --playlist "https://www.youtube.com/playlist?list=LL" --cookies ./cookies.txt --limit 5
```

### 6. 其它進階參數
* `--limit 5`：僅處理播放清單中最新前 5 部影片。
* `--force`：忽略歷史紀錄，強制重新求證已處理過的影片。
* `--output-dir ./my_reports`：自訂報告存放資料夾。

---

## 🔑 帳號輪替管理 (`agy-account`)

系統支援全域直接執行 `agy-account`：
```bash
agy-account list           # 查看所有已綁定帳號與真實 Email
agy-account current        # 顯示目前作用中的帳號
agy-account switch tool    # 切換至 tool (jamisliao.tool@gmail.com)
agy-account switch ai      # 切換至 ai (jamisliao.ai@gmail.com)
agy-account switch work    # 切換至 work (jamisliao.work@gmail.com)
agy-account rotate         # 自動輪替到下一個帳號
```

---

## 📁 專案結構
```text
yt-factcheck-bot/
├── bot.py               # 主進入點與排程排程器
├── fact_checker.py      # agy CLI 驅動核心與事實求證 Prompt 引擎
├── yt_fetcher.py        # YouTube 清單與影片中繼資料擷取
├── yt_transcriber.py    # 逐字稿與時間戳格式化模組
├── account_manager.py   # macOS Keychain 原生多帳號無感切換器
├── history.json         # 已處理影片紀錄檔
└── reports/             # 產出之 Markdown 求證研報庫
```
