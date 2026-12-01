#!/usr/bin/env python3
"""
事實查核與深度報告合成模組 (Fact-Checking & Synthesis Engine)
透過 agy CLI 驅動 Gemini (預設: gemini-3.8-flash-high) 進行逐字稿全篇解構、聯網搜尋查證與結構化報告產出。
支援 XRay 認知壓縮、首席架構師技術拆解與全網事實核查矩陣。
內建配額超限自動帳號輪替 (Account Rotation) 機制。
"""

import os
import sys
import subprocess
import time
from typing import Dict, Any, Optional
from account_manager import AccountManager


class FactChecker:
    def __init__(self, default_model: str = "gemini-3.8-flash-high", default_effort: str = "high"):
        self.default_model = default_model
        self.default_effort = default_effort
        self.mgr = AccountManager()

    def build_xray_prompt(self, video_info: Dict[str, Any], transcript_text: str, output_path: str) -> str:
        """構建融合 XRay 深度認知壓縮、首席架構師技術拆解與全聯網事實求證的旗艦 Prompt"""
        vid = video_info.get('id', 'unknown')
        title = video_info.get('title', '未知標題')
        uploader = video_info.get('uploader', '未知創作者')
        url = video_info.get('url', f"https://www.youtube.com/watch?v={vid}")
        upload_date = video_info.get('upload_date') or time.strftime("%Y%m%d")
        thumb = video_info.get('thumbnail') or f"https://img.youtube.com/vi/{vid}/maxresdefault.jpg"
        duration = video_info.get('duration_string') or "未知長度"

        return f"""
你是世界級首席軟體架構師兼頂尖智庫事實查核員（Fact Checker），精通 AI 工程、分散式系統、雲端原生架構與前沿技術研究。
你目前正在使用模型 `gemini-3.8-flash-high`。

請全面分析以下 YouTube 影片的逐字稿，啟動深度思考（Reasoning）與**主動聯網搜尋（Web Search）工具**，產出一份符合【XRay 認知壓縮 + 首席架構師技術拆解 + 全網事實查核】的極高密度 Markdown 研究報告。

【影片基本資訊】：
- 影片 ID：{vid}
- 原始標題：{title}
- 頻道/創作者：{uploader}
- 影片連結：{url}
- 發布時間：{upload_date}
- 影片時長：{duration}
- 封面圖連結：{thumb}
- 目標輸出路徑：{output_path}

【影片逐字稿 (含時間戳)】：
{transcript_text}

---

### 🚨【強制語言與排版規範（最高優先，不可違反）】：
1. **全篇嚴格使用繁體中文（Traditional Chinese）**，禁止使用簡體中文與大陸慣用語（例：「信息」→「資訊」、「代碼」→「程式碼」、「批處理」→「批次處理」、「質量」→「品質」、「全局」→「整體」、「通過」→「透過」、「根因」→「根本原因」）。專有名詞（如 API, LLM, RAG, MCP, GPU 等）可保留英文，並於寫作時默默修正逐字稿 ASR 同音誤識（**不單獨列 ASR 校正表**）。
2. **禁止使用占位符**（如「待填寫」、「詳細解釋這部分」等），所有區塊必須填入具體實質內容。
3. **篇幅與比例目標（黃金 20 / 55 / 25）**：全文長度嚴格控制在 **9 KB ~ 13.5 KB（硬上限 15 KB）**，兼顧閱讀流暢度與 Edge-TTS 語音朗讀體驗：
   - **開頭速覽與摘要（~20%）**：30 秒掌握全片五大重點與核心架構圖。
   - **全片脈絡還原（~55%）**：依時間軸拆為 4~6 段緊湊白話敘事，完整交代講者觀點、故事案例、關鍵數據與問答推演，讓讀者不看原片也能聽懂整部片。
   - **事實查核、評析與總結（~25%）**：只針對真的有錯誤、誇大或缺乏脈絡的關鍵主張做聯網查核；收束為架構權衡、明天可執行的落地步驟與 5 條深度總結。
4. **純 ASCII 草圖防呆**：繪製方框草圖時**禁止閉合右側直線**（只繪製左側與頂底橫線 `┌──` / `└──`），保持右側開放，以免字型渲染破版。
5. **標題清洗與雙重來源標記**：YAML `original_title` 與 H1 主標題必須萃取出乾淨、去標題黨的**繁體中文核心標題**；`source` 填 `"youtube-{vid}"`；YAML 必須包含 `source_url: "{url}"`，全文最末尾必須強制附上 `**Source URL:** {url}`。

---

### 【報告結構模板（必須完整產出，嚴禁省略任何章節）】：

```markdown
---
tags: [{{領域分類}}, {{標籤1}}, {{標籤2}}]
date: {upload_date}
read: false
source: "youtube-{vid}"
source_url: "{url}"
original_title: "{{乾淨繁體中文核心標題，不可含簡體字或標題黨噱頭}}"
channel: "{uploader}"
video_id: "{vid}"
duration: "{duration}"
domain: "{{領域分類：Agent架構 / AI工程 / AI工具 / AI視野}}"
---

# {{乾淨繁體中文核心標題}}

![Cover Image]({thumb})

原始來源與影片：[{title}]({url}) | 頻道：{uploader}

---

## SOURCE | 資訊源與背景
* **影片性質**：{{一句話交代講者／主持人身分、場合（研討會／專訪／教學）與影片長度定位}}
* **資訊品質**：高/中高/中/低 - {{依據講者背景、實證程度與立場客觀評估}}
* **觀看建議**：{{明確指出可跳過的廣告或無關段落時間戳，以及最值得細看的精華區間}}

## NAPKIN | 餐巾紙與 30 秒全片摘要
* **一句話**：{{用一句精煉白話概括整部影片的核心靈魂}}
* **全片五大重點速覽**：
  1. **{{重點標題 1}}**：{{一句話提煉核心觀點與關鍵事實}}
  2. **{{重點標題 2}}**：{{一句話提煉核心觀點與關鍵事實}}
  3. **{{重點標題 3}}**：{{一句話提煉核心觀點與關鍵事實}}
  4. **{{重點標題 4}}**：{{一句話提煉核心觀點與關鍵事實}}
  5. **{{重點標題 5}}**：{{一句話提煉核心觀點與關鍵事實}}

```text
┌───────────────────────────────────────────────
│ {{1 張純 ASCII 核心脈絡／架構草圖，保持右側開放}}
└───────────────────────────────────────────────
```

---

## 全片脈絡還原（依時間軸）

### 1. `[00:00–MM:SS]` {{第一階段主題標題}}
{{以 1~2 段緊湊流暢的白話敘事，還原這段講者／受訪者到底講了什麼故事、舉了什麼案例、提出哪些數據與論點；若是訪談，清楚交代核心提問與回應脈絡}}

### 2. `[MM:SS–MM:SS]` {{第二階段主題標題}}
{{以 1~2 段緊湊流暢的白話敘事還原該段核心內容與關鍵例證}}

### 3. `[MM:SS–MM:SS]` {{第三階段主題標題}}
{{以 1~2 段緊湊流暢的白話敘事還原該段核心內容與技術細節}}

### 4. `[MM:SS–MM:SS]` {{第四階段主題標題}}
{{依影片長度延伸至 4~6 段，確保全片從頭到尾脈絡完整、無大幅跳段}}

---

## 事實查核與爭議點（Fact-Check）
（利用 Web Search 工具針對片中客觀數據、技術宣稱、歷史事件交叉求證；**只列出真正存在時間差、數字落差、誇大或缺乏脈絡的 2~4 項關鍵點**，其餘無爭議內容一行帶過即可）
1. **{{爭議／待釐清項目 1}}（`[MM:SS]`）**：{{說明原片宣稱與全網查證後的真實脈絡或後續反轉}}
2. **{{爭議／待釐清項目 2}}（`[MM:SS]`）**：{{說明客觀查證結果}}

---

## 架構師評析與落地建議
* **核心架構權衡 (Trade-offs)**：{{剖析片中主張的優勢、隱藏代價／盲點，以及明確的適用邊界}}
* **明天就能做的三步落地**：
  1. **{{具體行動 1}}**：{{可立即執行的工程或工作流步驟}}
  2. **{{具體行動 2}}**：{{可立即執行的工程或工作流步驟}}
  3. **{{具體行動 3}}**：{{可立即執行的工程或工作流步驟}}

## 總結與結論
* **{{核心維度 1}}**：{{有深度的完整總結洞察}}
* **{{核心維度 2}}**：{{有深度的完整總結洞察}}
* **{{核心維度 3}}**：{{有深度的完整總結洞察}}
* **{{核心維度 4}}**：{{有深度的完整總結洞察}}
* **{{核心維度 5}}**：{{有深度的完整總結洞察}}

**Source URL:** {url}
```

請使用檔案寫入工具，將完整的 Markdown 報告直接寫入至目標檔案：
`{output_path}`
"""

    def build_prompt(self, video_info: Dict[str, Any], transcript_text: str, output_path: str,
                     style: str = "xray") -> str:
        """根據 style 選擇產出 Prompt，預設全面採用 XRay 旗艦骨架"""
        if style == "xray":
            return self.build_xray_prompt(video_info, transcript_text, output_path)
        return self.build_xray_prompt(video_info, transcript_text, output_path)

    def run_fact_check(self, video_info: Dict[str, Any], transcript_text: str, output_path: str,
                       model: Optional[str] = None, effort: Optional[str] = None,
                       exec_account: Optional[str] = "tool", restore_account: Optional[str] = "ai",
                       style: str = "xray") -> bool:
        """
        執行事實查核與深度報告合成：
        - 進入時自動切換至指定執行帳號 (例如: tool)
        - 若遇到帳號配額限制則自動輪替重試
        - 結束後 (無論成功或異常) 自動復原至指定帳號 (例如: ai)
        """
        model_name = model or self.default_model
        effort_val = effort or self.default_effort
        output_path = os.path.abspath(output_path)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        prompt = self.build_prompt(video_info, transcript_text, output_path, style=style)
        accounts = self.mgr.list_accounts()
        max_retries = max(len(accounts), 1)

        with self.mgr.temporary_context(target_alias=exec_account, restore_alias=restore_account):
            for attempt in range(max_retries):
                current_acc = self.mgr.get_current_profile() or "default"
                print(f"🤖 [嘗試 {attempt + 1}/{max_retries}] 正在以帳號 [{current_acc}] 執行 XRay 分析與全網事實查證...")
                print(f"   模型: {model_name} | 推理權重: {effort_val}")

                cmd = [
                    "agy",
                    "-p", prompt,
                    "--model", model_name,
                    "--mode", "auto",
                    "--dangerously-skip-permissions"
                ]
                if effort_val:
                    cmd.extend(["--effort", effort_val])

                try:
                    proc = subprocess.run(cmd, capture_output=True, text=True)
                    stdout = proc.stdout.strip()
                    stderr = proc.stderr.strip()

                    # 檢查目標路徑是否寫入成功
                    if os.path.exists(output_path) and os.path.getsize(output_path) > 100:
                        print(f"🎉 成功生成 XRay 求證報告！路徑: {output_path}")
                        return True

                    # 若模型輸出至 stdout 但未寫入檔案，進行自動提取與保存
                    if proc.returncode == 0 and len(stdout) > 200:
                        content = stdout
                        if content.startswith("```markdown"):
                            content = content[len("```markdown"):].strip()
                        if content.startswith("```"):
                            content = content[3:].strip()
                        if content.endswith("```"):
                            content = content[:-3].strip()

                        with open(output_path, "w", encoding="utf-8") as f:
                            f.write(content)
                        print(f"🎉 報告已成功保存 (從 stdout 提取)！路徑: {output_path}")
                        return True

                    # 檢查配額/速率限制
                    is_quota_error = any(kw in stderr.lower() for kw in [
                        "resource_exhausted", "quota", "rate limit", "429", "exhausted"
                    ])

                    if is_quota_error:
                        print(f"⚠️ 帳號 [{current_acc}] 遭遇配額限制 (Quota Exceeded)！")
                        if len(accounts) > 1 and attempt < max_retries - 1:
                            new_acc = self.mgr.rotate()
                            print(f"🔄 自動無人值守切換至下一帳號: [{new_acc}]，準備重新嘗試...")
                            time.sleep(2)
                            continue
                        else:
                            print("❌ 所有帳號配額皆已嘗試或無其他可用帳號。", file=sys.stderr)
                            break
                    else:
                        print(f"❌ agy 執行失敗 (代碼 {proc.returncode}):\n{stderr[:500]}", file=sys.stderr)
                        if len(accounts) > 1 and attempt < max_retries - 1:
                            new_acc = self.mgr.rotate()
                            print(f"🔄 嘗試切換帳號重試: [{new_acc}]...")
                            time.sleep(2)
                            continue
                        break

                except Exception as e:
                    print(f"❌ 執行過程發生例外: {e}", file=sys.stderr)
                    break

        return False
