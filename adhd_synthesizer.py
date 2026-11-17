#!/usr/bin/env python3
"""
高密度 ADHD 風格總結與精選必讀清單合成模組 (ADHD Synthesizer)
使用 gemini-3.8-flash-high 模型對當日所有分析整理後的影片進行深度提煉。

產出兩大核心模組：
1. 【一定要閱讀的六篇文件名稱 (Top 6 Must-Watch / Must-Read)】（附震撼金句與推薦理由）
2. 【ADHD 風格：今天我一定要知道的五件事】（極致壓縮、零廢話、高刺激、反直覺洞見與落地行動）
"""

import os
import re
import sys
import subprocess
from datetime import datetime
from typing import List, Dict, Any, Optional

from account_manager import AccountManager


class ADHDSynthesizer:
    def __init__(self, model: str = "gemini-3.8-flash-high", effort: str = "high"):
        self.model = model
        self.effort = effort
        self.mgr = AccountManager()

    @staticmethod
    def read_report_summary(file_path: str) -> Dict[str, Any]:
        """讀取報告的核心關鍵資訊"""
        data = {
            "path": file_path,
            "filename": os.path.basename(file_path),
            "title": os.path.basename(file_path).replace(".md", ""),
            "url": "",
            "channel": "",
            "napkin_formula": "",
            "napkin_sentence": "",
            "core_insights": [],
            "content_excerpt": ""
        }
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
            data["content_excerpt"] = content[:3500]

            # 抓取 URL
            url_match = re.search(r'source_url:\s*"?(https?://[^\s"]+)', content)
            if url_match:
                data["url"] = url_match.group(1)
            else:
                footer_url = re.search(r'\*\*Source URL:\*\*\s*(https?://[^\s\)]+)', content)
                if footer_url:
                    data["url"] = footer_url.group(1)

            # 抓取 original_title
            title_match = re.search(r'original_title:\s*"?(.*?)"?\n', content)
            if title_match:
                data["title"] = title_match.group(1)

            # 抓取 channel
            chan_match = re.search(r'channel:\s*"?(.*?)"?\n', content)
            if chan_match:
                data["channel"] = chan_match.group(1)

            # 抓取餐巾紙一句話
            one_sent = re.search(r'### 一句話\s*\n>\s*(.*?)(?=\n\n|\n###|\n##)', content, re.DOTALL)
            if one_sent:
                data["napkin_sentence"] = one_sent.group(1).strip()

            # 抓取公式
            formula = re.search(r'### 餐巾紙公式\s*\n>\s*(.*?)(?=\n\n|\n###|\n##)', content, re.DOTALL)
            if formula:
                data["napkin_formula"] = formula.group(1).strip()

        except Exception as e:
            print(f"⚠️ 讀取檔案 {file_path} 失敗: {e}", file=sys.stderr)

        return data

    def build_synthesis_prompt(self, reports_data: List[Dict[str, Any]], date_str: str) -> str:
        """構建 ADHD 風格總結與六大必讀 Prompt"""
        articles_context = []
        for idx, r in enumerate(reports_data, 1):
            articles_context.append(
                f"### 【文件 {idx}】：{r['title']}\n"
                f"- 來源連結：{r['url'] or '無'} | 創作者: {r['channel'] or '未知'}\n"
                f"- 餐巾紙一句話：{r['napkin_sentence'] or '無'}\n"
                f"- 核心內容摘錄：\n{r['content_excerpt']}\n"
            )
        all_context = "\n---\n".join(articles_context)

        return f"""
你是世界頂級智庫架構師兼頂級認知黑客，精通極高信息密度的認知傳遞，深受李宏毅式教學與 Felix Rieseberg 思想啟發。
你正在使用 `gemini-3.8-flash-high`。

請全面通讀今天整理的這 {len(reports_data)} 篇 YouTube 影片 XRay 深度技術報告，產出以下兩大高能量模組：

---

### 第一部分：【一定要閱讀的六篇文件名稱 (Top 6 Must-Watch / Must-Read)】
從中挑選出最具技術衝擊力、架構深度或實用價值的 6 部關鍵影片（若總數不足 6 篇，則按重要性全數列出並詳盡展開）：
針對每一篇，必須嚴格列出：
1. **文件名稱 / 標題**：乾淨精確的繁體中文標題（標註頻道與連結）。
2. **原片神級金句**：摘錄一句最具衝擊力的原片台詞或洞察。
3. **首席架構師推薦理由**：用 2~3 句話說清楚，為什麼這篇必須親自讀？它解決了什麼關鍵技術瓶頸或思維盲區？

---

### 第二部分：【ADHD 風格：今天我一定要知道的五件事】
針對 ADHD 讀者（注意力極度稀缺、對廢話零容忍、追求極限刺激與高密度多巴胺）量身定制：
- ❌ **絕對禁止**：學院派鋪陳、客套廢話、虛無縹緲的「重要性」、「綜上所述」。
- ✅ **風格特質**：單刀直入、直擊本質、語氣辛辣、高衝擊力、反直覺。
- **每一件事必須嚴格包含以下三段結構**：
  1. ⚡ **【一句話暴擊】**：如果不讀內文，只記一句話是什麼？
  2. 🧠 **【反直覺真相】**：99% 的工程師或主管都想錯了什麼？背後真實的底層邏輯是什麼？
  3. 🛠️ **【明天一開機能做什麼】**：跳過理論，明天早上進辦公室一開機就能執行的動作或架構決策。

---

【全域語言規範】：
全篇嚴格使用**繁體中文 (Traditional Chinese)**，使用台灣慣用詞（如「程式碼」、「架構」、「資訊」、「雜訊」）。

【今日分析整理之報告內容】：
{all_context}
"""

    def synthesize(self, report_paths: List[str], output_dir: str,
                   date_str: Optional[str] = None) -> Optional[str]:
        """執行 ADHD 風格總結生成並保存"""
        if not date_str:
            date_str = datetime.now().strftime("%Y%m%d")

        reports_data = [self.read_report_summary(p) for p in report_paths if os.path.exists(p)]
        if not reports_data:
            print("⚠️ 未找到任何有效的報告內容以供總結。", file=sys.stderr)
            return None

        print(f"\n🧠 正在啟動 gemini-3.8-flash-high 進行全篇深度總結與 ADHD 風格提煉 ({len(reports_data)} 篇文檔)...")
        prompt = self.build_synthesis_prompt(reports_data, date_str)

        cmd = [
            "agy",
            "-p", prompt,
            "--model", self.model,
            "--mode", "auto",
            "--dangerously-skip-permissions"
        ]
        if self.effort:
            cmd.extend(["--effort", self.effort])

        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            stdout = proc.stdout.strip()
            stderr = proc.stderr.strip()

            if proc.returncode == 0 and len(stdout) > 200:
                content = stdout
                if content.startswith("```markdown"):
                    content = content[len("```markdown"):].strip()
                if content.startswith("```"):
                    content = content[3:].strip()
                if content.endswith("```"):
                    content = content[:-3].strip()

                out_filename = f"{date_str}_ADHD_Must_Know_Synthesis.md"
                out_path = os.path.join(output_dir, out_filename)
                with open(out_path, "w", encoding="utf-8") as f:
                    f.write(content)

                print(f"🎉 成功產出 ADHD 精選總結報告！儲存於: {out_path}\n")
                return out_path
            else:
                print(f"❌ 生成 ADHD 總結失敗: {stderr[:300]}", file=sys.stderr)
        except Exception as e:
            print(f"❌ 呼叫 agy 失敗: {e}", file=sys.stderr)

        return None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 adhd_synthesizer.py <report1.md> [report2.md ...]")
        sys.exit(1)
    syn = ADHDSynthesizer()
    reports = sys.argv[1:]
    out_dir = os.path.dirname(os.path.abspath(reports[0]))
    syn.synthesize(reports, out_dir)
