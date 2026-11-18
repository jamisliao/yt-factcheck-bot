#!/usr/bin/env python3
"""
YouTube 全流程編排器 (Master Orchestrator Pipeline)
以 gemini-3.8-flash-high 為核心編排大腦，完整串接五大核心階段：
1. 影片擷取與逐字稿提取 (yt_fetcher + yt_transcriber，支援 Edge cookies 與本機 mlx-whisper)
2. XRay 認知壓縮與首席架構師深度技術拆解 (fact_checker)
3. 分領域深度總結生成 (domain_summarizer)
4. Subagent QC 品質保證與 6 大指標抽查 (qc_checker，單代理嚴格 <= 2 篇)
5. ADHD 風格極致總結與 Top-6 必讀清單合成 (adhd_synthesizer)
6. 雲端自動發布至 Vercel (jamisliao@gmail.com) 與 Cloudflare R2 (jamisliao.tool@gmail.com) (publisher)
"""

import os
import sys
import json
import shutil
from datetime import datetime
from typing import List, Dict, Any, Optional

from yt_fetcher import YouTubeFetcher
from yt_transcriber import YouTubeTranscriber
from fact_checker import FactChecker
from domain_summarizer import DomainSummarizer
from qc_checker import QCChecker
from adhd_synthesizer import ADHDSynthesizer
from publisher import Publisher

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_REPORTS_DIR = os.path.join(BASE_DIR, "reports")
HISTORY_FILE = os.path.join(BASE_DIR, "history.json")


class VideoOrchestrator:
    def __init__(self,
                 output_dir: str = DEFAULT_REPORTS_DIR,
                 model: str = "gemini-3.8-flash-high",
                 effort: str = "high",
                 account: Optional[str] = "tool",
                 restore_account: Optional[str] = "ai",
                 api_key: Optional[str] = None,
                 browser: Optional[str] = None,
                 cookies_file: Optional[str] = None,
                 vercel_account: str = "jamisliao@gmail.com",
                 cf_account: str = "jamisliao.tool@gmail.com"):
        self.output_dir = os.path.abspath(output_dir)
        self.model = model
        self.effort = effort
        self.account = account
        self.restore_account = restore_account
        self.api_key = api_key
        self.browser = browser
        self.cookies_file = cookies_file
        self.vercel_account = vercel_account
        self.cf_account = cf_account

        self.fetcher = YouTubeFetcher(api_key=api_key, browser=browser, cookies_file=cookies_file)
        self.transcriber = YouTubeTranscriber(browser=browser, cookies_file=cookies_file)
        self.checker = FactChecker(default_model=model, default_effort=effort)
        self.domain_summarizer = DomainSummarizer(model=model, effort=effort)
        self.qc_checker = QCChecker(model=model, effort=effort)
        self.adhd_synthesizer = ADHDSynthesizer(model=model, effort=effort)
        self.publisher = Publisher(vercel_target_account=vercel_account, cf_target_account=cf_account)

        os.makedirs(self.output_dir, exist_ok=True)
        self.history = self._load_history()

    def _load_history(self) -> Dict[str, Any]:
        if os.path.exists(HISTORY_FILE):
            try:
                with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception:
                pass
        return {}

    def _save_history(self):
        try:
            with open(HISTORY_FILE, "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️ 儲存歷史紀錄失敗: {e}", file=sys.stderr)

    @staticmethod
    def _sanitize_filename(name: str) -> str:
        safe = "".join(c for c in name if c.isalnum() or c in (' ', '_', '-', '(', ')')).strip()
        return safe[:50] or "video"

    def process_single_video(self, video_info: Dict[str, Any], force: bool = False) -> Optional[str]:
        """階段 1 & 2: 擷取逐字稿並執行 XRay 深度技術拆解"""
        vid = video_info['id']
        title = video_info['title']

        if not force and vid in self.history:
            prev = self.history[vid]
            if prev.get("status") == "success" and os.path.exists(prev.get("report_path", "")):
                print(f"⏩ [已處理跳過] {title} -> {prev.get('report_path')}")
                return prev.get("report_path")

        print(f"\n🎬 開始處理影片: {title} ({video_info['url']})")
        transcript_res = self.transcriber.fetch(vid)
        if not transcript_res or not transcript_res.get('formatted_text'):
            print(f"⚠️ 無法取得逐字稿: {title}", file=sys.stderr)
            self.history[vid] = {
                "title": title, "url": video_info['url'], "uploader": video_info.get('uploader'),
                "status": "no_transcript", "processed_at": datetime.now().isoformat()
            }
            self._save_history()
            return None

        date_prefix = video_info.get('upload_date') or datetime.now().strftime("%Y%m%d")
        safe_title = self._sanitize_filename(title)
        filename = f"{date_prefix}_{safe_title}_{vid}.md"
        report_path = os.path.join(self.output_dir, filename)

        success = self.checker.run_fact_check(
            video_info=video_info,
            transcript_text=transcript_res['formatted_text'],
            output_path=report_path,
            model=self.model,
            effort=self.effort,
            exec_account=self.account,
            restore_account=self.restore_account,
            style="xray"
        )

        if success:
            self.history[vid] = {
                "title": title, "url": video_info['url'], "uploader": video_info.get('uploader'),
                "status": "success", "processed_at": datetime.now().isoformat(), "report_path": report_path
            }
            self._save_history()
            return report_path
        else:
            self.history[vid] = {
                "title": title, "url": video_info['url'], "uploader": video_info.get('uploader'),
                "status": "failed", "processed_at": datetime.now().isoformat()
            }
            self._save_history()
            return None

    def run_pipeline(self, video_urls: List[str], force: bool = False,
                     run_qc: bool = True, run_domains: bool = True,
                     run_adhd: bool = True, publish: bool = False) -> Dict[str, Any]:
        """執行全流程編排"""
        results = {
            "reports": [],
            "domain_summaries": [],
            "qc_report": None,
            "adhd_summary": None,
            "qc_passed": False,
            "published": False
        }

        print("\n" + "=" * 70)
        print("🚀 啟動 YouTube XRay 認知分析與全流程編排管線 (gemini-3.8-flash-high)")
        print(f"   輸入影片數: {len(video_urls)} 部 | 強制重跑: {force}")
        print("=" * 70)

        # 階段 1 & 2: 解析影片並產出 XRay 報告
        report_paths = []
        for idx, u in enumerate(video_urls, 1):
            print(f"\n[進度: {idx}/{len(video_urls)}] 檢索影片資訊: {u}")
            vinfo = self.fetcher.get_single_video_info(u)
            if not vinfo:
                print(f"❌ 無法解析該影片網址: {u}", file=sys.stderr)
                continue
            rpath = self.process_single_video(vinfo, force=force)
            if rpath:
                report_paths.append(rpath)

        results["reports"] = report_paths
        if not report_paths:
            print("⚠️ 未產出任何有效報告，終止後續管線。")
            return results

        # 階段 3: 生成領域總結
        domain_files = []
        if run_domains:
            print("\n" + "-" * 60)
            print("📑 階段 3: 生成分領域深度總結 (Domain Summaries)...")
            domain_out_dir = os.path.join(self.output_dir, "領域總結")
            domain_files = self.domain_summarizer.run_all(report_paths, output_dir=domain_out_dir)
            results["domain_summaries"] = domain_files

        # 階段 4: Subagent QC 品質抽查 (單一代理最多 2 篇)
        if run_qc:
            print("\n" + "-" * 60)
            print("🛡️ 階段 4: Subagent QC 品質驗證 (單一代理最多 2 篇)...")
            qc_pass, qc_report_file = self.qc_checker.audit_all(
                report_paths=report_paths,
                domain_summary_paths=domain_files,
                output_dir=self.output_dir
            )
            results["qc_passed"] = qc_pass
            results["qc_report"] = qc_report_file

        # 階段 5: ADHD 風格總結與 Top 6 必讀清單
        if run_adhd:
            print("\n" + "-" * 60)
            print("🧠 階段 5: ADHD 風格總結與 Top-6 精選必讀合成...")
            adhd_file = self.adhd_synthesizer.synthesize(report_paths, output_dir=self.output_dir)
            results["adhd_summary"] = adhd_file

        # 階段 6: 部署發布至 Vercel 與 Cloudflare R2
        if publish:
            print("\n" + "-" * 60)
            print("☁️ 階段 6: 發布至 Vercel (jamisliao@gmail.com) 與 Cloudflare R2 (jamisliao.tool@gmail.com)...")
            ok_preflight, errs = self.publisher.validate_preflight(report_paths, domain_files)
            if not ok_preflight:
                print("❌ 發布前防呆檢查失敗，阻斷部署！錯誤清單:", file=sys.stderr)
                for e in errs:
                    print(f"  - {e}", file=sys.stderr)
            else:
                # 執行發布
                web_dir = os.path.join(self.output_dir, "web_export")
                os.makedirs(web_dir, exist_ok=True)
                # 產生最新 index.html 指標
                if results["adhd_summary"]:
                    shutil.copy(results["adhd_summary"], os.path.join(web_dir, "latest_adhd_summary.md"))
                pub_ok = self.publisher.deploy_to_vercel(web_dir)
                results["published"] = pub_ok

        print("\n" + "=" * 70)
        print("🏁 全流程編排執行完畢！")
        print(f"   總報告數: {len(report_paths)} | 領域總結: {len(domain_files)}")
        print(f"   QC 結果: {'PASS' if results['qc_passed'] else 'REVIEW'} | ADHD 總結: {results['adhd_summary']}")
        print("=" * 70 + "\n")

        return results
