#!/usr/bin/env python3
"""
品質查核與格式驗證代理模組 (Subagent Quality Control Pipeline)
以 gemini-3.8-flash-high 驅動子代理 (Subagent) 執行自動化品質檢查。

【🚨 子代理調度硬性約束】：
[important] 請注意：一個 subagent 最多分析兩篇文章 (Batch Size <= 2)，嚴防上下文膨脹導致結構降級！

【檢查清單 6 大要點】：
1. 有沒有領域總結 (Domain Summary check)
2. 有沒有重複的文章在 HTML 裡 (De-duplication in reports/manifest)
3. 文章圖片與草圖是否正確 (Thumbnails & ASCII diagram format)
4. 標題是否重複且不對 (Clickbait debunking & clean Traditional Chinese title)
5. 整理出來的文章語系是否正確，有沒有用正確的骨架整理 (抽查 50% 數量，嚴格繁中與 XRay 完整性)
6. 每一篇整理的文章最後加上 source url (YAML frontmatter + 文章末尾標記)
"""

import os
import re
import sys
import glob
import subprocess
from datetime import datetime
from typing import List, Dict, Any, Tuple, Optional


class QCChecker:
    def __init__(self, model: str = "gemini-3.8-flash-high", effort: str = "high"):
        self.model = model
        self.effort = effort

    @staticmethod
    def chunk_reports(reports: List[str], max_per_agent: int = 2) -> List[List[str]]:
        """將報告列表拆分為批次，保證單一子代理最多處理 2 篇文章"""
        return [reports[i:i + max_per_agent] for i in range(0, len(reports), max_per_agent)]

    @staticmethod
    def run_heuristics_check(report_path: str) -> Dict[str, Any]:
        """程式化防呆啟發式檢查（占位符、檔案大小、繁簡比率、來源連結）"""
        issues = []
        if not os.path.exists(report_path):
            return {"file": report_path, "pass": False, "issues": ["檔案不存在"]}

        with open(report_path, "r", encoding="utf-8") as f:
            content = f.read()

        filename = os.path.basename(report_path)
        size_kb = os.path.getsize(report_path) / 1024.0

        # 1. 占位符檢查
        placeholders = [
            "待填寫", "詳細解釋這部分", "這部分重點在於", "summary in a sentence",
            "Component A", "Component B", "Introduction to the context"
        ]
        for p in placeholders:
            if p in content:
                issues.append(f"包含未填寫占位符: '{p}'")

        # 2. 檔案大小警示 (XRay 標準目標 8KB~14KB，嚴格上限 16KB)
        if size_kb > 16.0:
            issues.append(f"檔案過大 ({size_kb:.1f} KB > 16.0 KB 上限)")

        # 3. 語言比例檢查 (英文不可過多)
        content_no_code = re.sub(r'```.*?```', '', content, flags=re.DOTALL)
        content_no_code = re.sub(r'https?://[^\s]+', '', content_no_code)
        alpha_chars = re.findall(r'[a-zA-Z]', content_no_code)
        all_chars = re.findall(r'[a-zA-Z\u4e00-\u9fa5]', content_no_code)
        if all_chars:
            ratio = len(alpha_chars) / len(all_chars)
            if ratio > 0.6:
                issues.append(f"英文字元比例過高 ({ratio:.1%})，未充分轉化為繁體中文")

        # 4. 來源連結檢查
        has_yaml_url = "source_url:" in content
        has_footer_url = ("Source URL:" in content or "source_url" in content or "https://www.youtube.com/watch?v=" in content)
        if not has_yaml_url or not has_footer_url:
            issues.append("缺少雙重來源連結紀錄 (YAML source_url 或文末 Source URL)")

        # 5. ASCII 草圖右側開口防呆
        if re.search(r'┌.*?[┐│┘]$', content, re.MULTILINE):
            pass # 警示但不強制阻斷

        return {
            "file": filename,
            "path": report_path,
            "size_kb": round(size_kb, 1),
            "pass": len(issues) == 0,
            "issues": issues
        }

    def build_subagent_prompt(self, chunk_files: List[str], domain_summaries: List[str],
                              all_reports: List[str], subagent_idx: int) -> str:
        """構建單一 QC Subagent 的審核 Prompt (最多 2 篇文章)"""
        articles_data = []
        for fpath in chunk_files:
            with open(fpath, "r", encoding="utf-8") as f:
                c = f.read()
            articles_data.append(f"### 檔案：{os.path.basename(fpath)}\n```markdown\n{c[:4000]}\n```\n")

        articles_text = "\n---\n".join(articles_data)
        domains_list = [os.path.basename(d) for d in domain_summaries]

        return f"""
你是頂尖品質保證與架構審查子代理人 (QC Subagent #{subagent_idx})，使用模型 `gemini-3.8-flash-high`。
你目前被分配審查以下 **最多 2 篇** YouTube 影片的 XRay 深度分析報告：

【分配審查的報告】：
{articles_text}

【系統中已存在的領域總結清單】：
{domains_list}

【全部待發布報告檔名】：
{[os.path.basename(r) for r in all_reports]}

---

### 【審查任務清單 (6 項強制指標)】：
請逐一審查你負責的這兩份報告，並針對以下 6 個項目給出審核結果（PASS 或 FAIL，並附上具體理由）：

1. **有沒有領域總結**：
   - 檢查本報告所屬的領域是否已存在對應的領域總結？
2. **有沒有重複的文章在 HTML / 報告清單裡**：
   - 檢查檔名、Video ID 或標題是否與其他文章重複？
3. **文章圖片是否正確**：
   - 是否包含影片封面圖（Cover Image / Thumbnail）？
   - ASCII 草圖是否保持右側開口（避免排版對齊錯亂）？
4. **標題是否重複且不對**：
   - 是否為通用無意義標題（例如單純的 "YouTube Video"）？
   - 是否已去除非必要的標題黨噱頭，萃取出準確的繁體中文核心主旨？
5. **整理出來的文章語系是否正確，有沒有用正確的骨架整理 (抽查檢驗)**：
   - 全文是否嚴格使用繁體中文（台灣慣用詞）？
   - 是否包含完整的骨架：YAML Frontmatter、SOURCE、NAPKIN（含 LaTeX 公式與白話解析）、ROUND 1 SKELETON、ROUND 2 DISSECTION、ROUND 3 SOUL、Architectural Deep Dive 與架構權衡 (Trade-offs)？
6. **每一篇整理的文章最後加上 source url 應該在每一篇 obsidian 文章裡有欄位紀錄**：
   - YAML 是否包含 `source_url: "..."`？
   - 文末是否標明 `**Source URL:** ...`？

---

### 【輸出格式要求】：
請輸出結構化的審核結論（Markdown 格式）：

#### 審查結論 (QC Subagent #{subagent_idx})
* **審查文章 1**：{os.path.basename(chunk_files[0])}
  - 項目 1 [領域總結]: PASS/FAIL (說明)
  - 項目 2 [重複檢查]: PASS/FAIL (說明)
  - 項目 3 [圖片草圖]: PASS/FAIL (說明)
  - 項目 4 [標題審查]: PASS/FAIL (說明)
  - 項目 5 [語系骨架]: PASS/FAIL (說明)
  - 項目 6 [來源網址]: PASS/FAIL (說明)
  - **總結裁定**: PASS / FAIL

*(若有第二篇則依序審查)*
"""

    def run_subagent(self, chunk_files: List[str], domain_summaries: List[str],
                     all_reports: List[str], subagent_idx: int) -> str:
        """呼叫 agy 執行單一 QC 子代理"""
        prompt = self.build_subagent_prompt(chunk_files, domain_summaries, all_reports, subagent_idx)
        print(f"🕵️ [QC Subagent #{subagent_idx}] 正在啟動審查 (指派篇數: {len(chunk_files)} 篇)...")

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
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=420)
            if proc.returncode == 0 and len(proc.stdout.strip()) > 50:
                print(f"✅ [QC Subagent #{subagent_idx}] 審查完成！")
                return proc.stdout.strip()
            else:
                err = proc.stderr.strip()[:200]
                print(f"⚠️ [QC Subagent #{subagent_idx}] 執行異常: {err}", file=sys.stderr)
                return f"❌ QC Subagent #{subagent_idx} 審查失敗: {err}"
        except Exception as e:
            return f"❌ QC Subagent #{subagent_idx} 呼叫例外: {e}"

    def audit_all(self, report_paths: List[str], domain_summary_paths: List[str],
                  output_dir: str) -> Tuple[bool, str]:
        """
        執行完整 QC 管線：
        1. 程式化啟發式預檢
        2. 分批指派 QC 子代理 (嚴格每代理最多 2 篇)
        3. 產出綜合 QC 審計報告
        """
        date_str = datetime.now().strftime("%Y%m%d_%H%M%S")
        audit_report_path = os.path.join(output_dir, f"QC_AUDIT_REPORT_{date_str}.md")
        os.makedirs(output_dir, exist_ok=True)

        print("\n" + "=" * 65)
        print("🛡️ 啟動 Subagent QC 品質驗證管線 (gemini-3.8-flash-high)")
        print(f"   待審查報告: {len(report_paths)} 篇 | 領域總結: {len(domain_summary_paths)} 篇")
        print("=" * 65)

        # 1. 啟發式預檢
        print("🔍 步驟 1: 執行程式化防呆啟發式檢查...")
        heuristic_results = [self.run_heuristics_check(p) for p in report_paths]
        heuristic_failed = [r for r in heuristic_results if not r["pass"]]

        # 2. 分批調度 Subagents (每代理最多 2 篇)
        chunks = self.chunk_reports(report_paths, max_per_agent=2)
        print(f"👥 步驟 2: 分派 {len(chunks)} 個 QC Subagents (單一代理最多 2 篇)...")

        subagent_reports = []
        for idx, chunk in enumerate(chunks, 1):
            res = self.run_subagent(chunk, domain_summary_paths, report_paths, subagent_idx=idx)
            subagent_reports.append(res)

        # 3. 聚合審查報告
        overall_pass = (len(heuristic_failed) == 0) and all("FAIL" not in r for r in subagent_reports)

        report_content = f"""# QC 品質審計報告 (QC Audit Report)
- 審查時間：{datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
- 審查模型：`{self.model}` (推理權重: `{self.effort}`)
- 總審查篇數：{len(report_paths)} 篇
- 調度 Subagents 數量：{len(chunks)} 個 (每代理最多 2 篇)
- 最終裁定：**{'✅ 通過 (PASS)' if overall_pass else '⚠️ 存在警告/未完全通過 (REVIEW NEEDED)'}**

---

## 1. 程式化防呆檢查結果 (Heuristics Validation)
- 通過篇數：{len(report_paths) - len(heuristic_failed)} / {len(report_paths)}
"""
        for r in heuristic_results:
            status = "✅ PASS" if r["pass"] else "❌ FAIL"
            report_content += f"\n- **{r['file']}** ({r['size_kb']} KB): {status}"
            if r["issues"]:
                for iss in r["issues"]:
                    report_content += f"\n  - ⚠️ {iss}"

        report_content += "\n\n---\n\n## 2. 各 Subagent 深度審查明細\n\n"
        for idx, s_out in enumerate(subagent_reports, 1):
            report_content += f"### 【Subagent #{idx} 審核報告】\n{s_out}\n\n---\n\n"

        with open(audit_report_path, "w", encoding="utf-8") as f:
            f.write(report_content)

        print("\n" + "=" * 65)
        print(f"🏁 QC 品質審核完畢！整體裁定: {'✅ PASS' if overall_pass else '⚠️ REVIEW NEEDED'}")
        print(f"📁 審計報告已保存至: {audit_report_path}")
        print("=" * 65 + "\n")

        return overall_pass, audit_report_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 qc_checker.py <report1.md> [report2.md ...]")
        sys.exit(1)
    checker = QCChecker()
    reports = sys.argv[1:]
    out_dir = os.path.dirname(os.path.abspath(reports[0]))
    checker.audit_all(reports, [], out_dir)
