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
1. **全篇嚴格使用繁體中文（Traditional Chinese）**，禁止使用簡體中文與大陸慣用語（例：「信息」→「資訊」、「代碼」→「程式碼」、「批處理」→「批次處理」、「質量」→「品質」、「全局」→「整體」、「通過」→「透過」、「根因」→「根本原因」）。專有名詞（如 API, LLM, RAG, MCP, GPU 等）可保留英文。
2. **禁止使用占位符**（如「待填寫」、「詳細解釋這部分」等），所有區塊必須填入具體實質內容。
3. **篇幅與深度目標**：全文長度控制在 8KB ~ 14KB（嚴格上限 16KB），保留至少 50% 的核心技術細節與具體實作。
4. **餐巾紙公式標準**：使用 LaTeX 語法包裹於 `$$...$$` 中，並附上 `> **公式白話解析**：`。
5. **純 ASCII 草圖防呆**：繪製方框草圖時**禁止閉合右側直線**（只繪製左側與頂底橫線 `┌──` / `└──`），保持右側開放，以免字型渲染破版。
6. **雙重來源標記**：YAML frontmatter 必須包含 `source_url: "{url}"`，全文最末尾必須強制附上 `**Source URL:** {url}`。

---

### 【報告結構模板（必須完整產出，嚴禁省略任何章節）】：

```markdown
---
tags: [AI工程, 系統架構, 前沿技術]
date: {upload_date}
read: false
source: "youtube"
source_url: "{url}"
original_title: "{title}"
channel: "{uploader}"
video_id: "{vid}"
duration: "{duration}"
domain: "AI工程"
---

# {title} (XRay & Fact-Check Analysis)

![Cover Image]({thumb})

原始來源與影片：[{title}]({url}) | 創作者：{uploader}

---

## SOURCE | 資訊源評估
* **準確性**: 高/中/低 - {{依據講者背景、論據嚴謹度與查核結果評估}}
* **易理解性**: 高/中/低 - {{評估觀看與學習門檻}}
* **觀看策略建議**: {{給讀者的具體觀看或精讀建議}}

## NAPKIN | 餐巾紙
* **一句話**：{{如果只能用一句話概括全片核心靈魂}}
* **餐巾紙公式**：
$$\\text{{核心公式}} = \\dots$$
> **公式白話解析**：{{白話說明輸入、權衡與輸出}}
* **行動觸發**：{{看完影片明天立刻能動手做的一件事}}

### 餐巾紙草圖
```text
┌──────────────────────────
│ {{純 ASCII 草圖，展示核心架構，保持右側開放}}
└──────────────────────────
```

## ROUND 1: SKELETON | 骨架掃描
**"這部影片在說什麼"**
* **核心問題**: {{講者試圖回答什麼核心瓶頸或問題？}}
* **核心答案**: {{講者給出的終極解答（一句話）}}
* **論證結構**: {{演繹 / 歸納 / 實戰案例 / 對比反差}}

### 章節/時間軸骨架
1. **[00:00] {{章節一}}**: {{核心論點，精簡提煉}}
2. **[MM:SS] {{章節二}}**: {{核心論點}}
3. ...

## ROUND 2: DISSECTION | 血肉解剖
**"憑什麼這麼說"**

### 論證鏈
```text
┌──────────────────────────
│ {{前提1}} --> {{前提2}} --> {{結論}} (保持右側開放)
└──────────────────────────
```

### 關鍵證據 (含時間戳)
1. **[MM:SS] {{證據一}}**: {{講者提出的具體案例、數據或實作測試}}
2. **[MM:SS] {{證據二}}**: {{詳細內容}}
3. **[MM:SS] {{證據三}}**: {{詳細內容}}

### ASR 聽力同音字/專業術語校正表
* **[MM:SS] 原始字幕誤識**：`{{誤識別詞}}` ➔ **更正**：`{{正確專業名詞}}`（說明：{{技術脈絡}}）
* ...

### 事實主張提取與全聯網查證對照矩陣
(利用 Web Search 工具針對片中客觀數據、技術成果、歷史事件進行交叉求證，給予明確評級：【✅ 查證屬實】、【⚠️ 部分不符 / 缺乏脈絡】、【❌ 內容有誤 / 假訊息】、【❓ 尚無定論】)

* **[MM:SS] 事實主張 1：{{原始宣稱}}**
  - **查核評級**：【✅ 查證屬實】/【⚠️ 部分不符】/【❌ 內容有誤】
  - **查核事實說明**：{{詳盡的客觀背景與交叉比對細節}}
  - **佐證來源**：[{{來源名稱}}]({{來源超連結}})

* **[MM:SS] 事實主張 2：{{原始宣稱}}**
  - **查核評級**：...
  - ...

### 隱形假設與邊界條件
* **隱形假設**:
  * {{講者沒明說但推論必須成立的前提}}
* **邊界條件 (失效場景)**:
  * {{在什麼具體場景或負載下該結論會失效？}}

## ROUND 3: SOUL | 靈魂提取
**"還能怎麼用"**
* **說者盲點/誇大處**: {{講者忽略了什麼工程代價或商業現實？}}
* **知識連接**: {{與現有架構或經典理論的交叉點}}
* **行動觸發**: {{工程團隊看完應當做出的具體改變}}

### 留白提問 (Guided Reflection)
* **提問 1**：{{提出一個無標準答案的開放性架構問題}}
  * **架構師視角 (引導思路)**：{{給予一段深入的破局思路，強迫讀者建立思考框架}}
* **提問 2**：{{第二個開放性提問}}
  * **架構師視角 (引導思路)**：{{引導思路}}

### 跨域映射
* 在 **{{領域A}}**，這叫 **{{概念A}}**
* 在 **{{領域B}}**，這叫 **{{概念B}}**

## DEEP READ | 精讀指引 (Must-Watch Segments)
1. **[MM:SS] {{關鍵精華段落標題}}**
   * *「{{摘錄一句原片最具震撼力的金句}}」*
   * **推薦理由**: {{為什麼這段最具高密度價值}}
2. **[MM:SS] {{關鍵精華段落標題}}**
   * *「{{摘錄金句}}」*
   * **推薦理由**: {{推薦理由}}

## STRUCTURE MAP | 全片架構結構圖
```text
┌──────────────────────────
│ {{全片系統邏輯圖，純 ASCII，保持右側開放}}
└──────────────────────────
```

---

# {title} (Architectural Deep Dive)

## 前言/背景
{{簡短說明此主題解決什麼深層工程問題與架構痛點}}

## 章節詳細技術拆解
### {{技術核心主題 1}}
{{深入拆解技術原理、演算法、工作流程與工程實現細節，保留關鍵代碼/設定範例}}

#### 架構權衡 (Trade-offs)
* **優勢 (Pros)**：{{架構收益}}
* **劣勢與成本 (Cons & Overheads)**：{{複雜度、延遲、資源開銷}}
* **選型建議**：{{何時該用、何時不該用}}

### {{技術核心主題 2}}
{{深入拆解...}}
#### 架構權衡 (Trade-offs)
...

## 總結與結論
* **核心技術洞察 1**：{{洞察與架構建議}}
* **核心技術洞察 2**：{{洞察與架構建議}}
* **核心技術洞察 3**：{{洞察與架構建議}}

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
