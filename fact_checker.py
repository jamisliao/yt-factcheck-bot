#!/usr/bin/env python3
"""
事實查核與深度報告合成模組 (Fact-Checking & Synthesis Engine)
透過 agy CLI 驅動 Gemini 進行逐字稿全篇解構、聯網搜尋查證與結構化報告產出。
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

    def build_prompt(self, video_info: Dict[str, Any], transcript_text: str, output_path: str) -> str:
        """構建深度事實查核與報告生成的嚴謹 Prompt"""
        return f"""
你是一位國際頂尖智庫的資深事實查核員（Fact Checker）與跨領域產業研究員。
請全面分析以下 YouTube 影片的逐字稿，並嚴格執行「全網事實求證」。

【影片基本資訊】：
- 影片標題：{video_info.get('title')}
- 頻道/創作者：{video_info.get('uploader')}
- 影片連結：{video_info.get('url')}
- 發布時間：{video_info.get('upload_date') or '未知'}
- 報告預定儲存路徑：{output_path}

【影片逐字稿 (含時間戳)】：
{transcript_text}

---

### 【任務核心指令】：
請依循嚴謹的研究方法論，利用你的深度思考（Reasoning）與**主動聯網搜尋（Web Search）工具**，完成以下四個階段的研究工作，並產出一份完整的 Markdown 求證研究報告：

#### 階段一：影片內容深度解構
1. **執行摘要 (Executive Summary)**：精練歸納全片核心主旨（200~300 字）。
2. **關鍵論點架構 (Key Arguments)**：條列講者的 3~5 個主要核心論點，以及其背後的推導邏輯。

#### 階段二：事實主張提取與全聯網求證 (本報告核心重點)
1. **提取具體驗證價值的事實主張 (Verifiable Claims)**：
   - 提取逐字稿中所有「客觀事實」宣稱（包含：具體統計數據、百分比、金額規模、歷史事件、法規政策、科學/技術成果、名人發言、機構報告引用等）。
   - 主動過濾掉單純的個人情緒抒發、審美感受或無法驗證的哲學看法。
2. **執行深度聯網交叉查驗**：
   - 針對每一個提取出的事實主張，**主動進行網路搜尋**，優先檢索權威第一手來源（政府統計、原始研究論文/arXiv、官方財報、主管機關法規、權威通訊社新聞）。
   - 依據客觀證據，給予明確評級：
     - **【✅ 查證屬實】**：宣稱與客觀事實與最新數據完全吻合。
     - **【⚠️ 部分不符 / 缺乏脈絡】**：數字存在誇大、過期、去脈絡化或缺乏重要前置條件。
     - **【❌ 內容有誤 / 假訊息】**：宣稱與客觀事實有明顯出入或已被權威機構闢謠。
     - **【❓ 尚無定論 / 無法查證】**：屬學界爭議中觀點、預測性言論，或缺乏可靠第三方紀錄。
3. **編制「事實查核對照矩陣」**：
   - 欄位包含：[時間戳記]、[影片原始宣稱]、[查核評級]、[查核事實說明與背景]、[佐證來源與超連結]。

#### 階段三：綜合評論與知識校正 (Analyst Verdict & Takeaways)
1. 評估全片整體的「事實可靠度指數」（例如：高 / 中 / 偏低，並說明理由）。
2. 指出影片可能存在的認知偏差（如倖存者偏差、以偏概全、引用未經同行評審的論文等）。
3. 給讀者的一句話建議：觀眾在吸收本片知識時應注意哪些盲點。

#### 階段四：檔案寫入
請使用你的檔案寫入工具，將完整的 Markdown 報告直接寫入至目標檔案：
`{output_path}`
"""

    def run_fact_check(self, video_info: Dict[str, Any], transcript_text: str, output_path: str,
                       model: Optional[str] = None, effort: Optional[str] = None,
                       exec_account: Optional[str] = "tool", restore_account: Optional[str] = "ai") -> bool:
        """
        執行事實查核任務：
        - 進入時自動切換至指定執行帳號 (例如: tool)
        - 若遇到帳號配額限制則自動輪替重試
        - 結束後 (無論成功或異常) 自動復原至指定帳號 (例如: ai)
        """
        model_name = model or self.default_model
        effort_val = effort or self.default_effort
        output_path = os.path.abspath(output_path)
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        prompt = self.build_prompt(video_info, transcript_text, output_path)
        accounts = self.mgr.list_accounts()
        max_retries = max(len(accounts), 1)

        with self.mgr.temporary_context(target_alias=exec_account, restore_alias=restore_account):
            for attempt in range(max_retries):
                current_acc = self.mgr.get_current_profile() or "default"
                print(f"🤖 [嘗試 {attempt + 1}/{max_retries}] 正在以帳號 [{current_acc}] 執行分析與事實查證...")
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

                    # 檢查是否寫入成功
                    if os.path.exists(output_path) and os.path.getsize(output_path) > 100:
                        print(f"🎉 成功生成求證報告！路徑: {output_path}")
                        return True

                    # 若模型有輸出但未寫入檔案，作為 fallback 寫入
                    if proc.returncode == 0 and len(stdout) > 200:
                        with open(output_path, "w", encoding="utf-8") as f:
                            f.write(stdout)
                        print(f"🎉 報告已保存 (從 stdout 提取)！路徑: {output_path}")
                        return True

                    # 檢查是否為配額/速率限制錯誤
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
