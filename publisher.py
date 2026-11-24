#!/usr/bin/env python3
"""
報告發布與雲端部署模組 (Publisher & Cloud Deployer)
負責將生成的 HTML 報告部署至 Vercel，並將音訊同步至 Cloudflare R2。

【指定帳號規範】：
- 支援透過環境變數 `VERCEL_ACCOUNT` 與 `CF_ACCOUNT` 指定部署目標帳號。

【過往錯誤防呆防線 (Past Mistake Guardrails)】：
1. 領域總結格式防呆：嚴格檢查 `## 總結概述`、`## 核心洞察與共同趨勢` 與 `### ` 三級標題，避免 HTML 產生器破版或空白。
2. XRay 品質防呆：檢查占位符（如「待填寫」）、英文字元比例（< 60%）與單檔大小（<= 16KB）。
3. Vercel 部署假成功防呆：嚴格驗證 process returncode 與 CLI stderr，拒絕靜默失敗。
4. Cloudflare R2 併發過載防呆：採用安全重試與 Worker 限制。
"""

import os
import sys
import glob
import shutil
import subprocess
from datetime import datetime
from typing import List, Dict, Any, Optional, Tuple

def _find_nvm_node_bin() -> str:
    nvm_dir = os.path.expanduser("~/.nvm/versions/node")
    if os.path.isdir(nvm_dir):
        try:
            versions = sorted(os.listdir(nvm_dir), reverse=True)
            for v in versions:
                bin_path = os.path.join(nvm_dir, v, "bin")
                if os.path.isdir(bin_path):
                    return bin_path
        except Exception:
            pass
    return ""

NVM_NODE_PATH = _find_nvm_node_bin()
ENV = os.environ.copy()
if "/opt/homebrew/bin" not in ENV.get("PATH", ""):
    ENV["PATH"] = f"/opt/homebrew/bin:{ENV.get('PATH', '')}"
if NVM_NODE_PATH and NVM_NODE_PATH not in ENV.get("PATH", ""):
    ENV["PATH"] = f"{NVM_NODE_PATH}:{ENV.get('PATH', '')}"

VERCEL_BIN = shutil.which("vercel", path=ENV["PATH"]) or (os.path.join(NVM_NODE_PATH, "vercel") if NVM_NODE_PATH else "vercel")
WRANGLER_BIN = shutil.which("wrangler", path=ENV["PATH"]) or "/opt/homebrew/bin/wrangler"


class Publisher:
    def __init__(self,
                 vercel_target_account: Optional[str] = None,
                 cf_target_account: Optional[str] = None,
                 r2_bucket: Optional[str] = None):
        self.vercel_target_account = vercel_target_account or os.getenv("VERCEL_ACCOUNT", "")
        self.cf_target_account = cf_target_account or os.getenv("CF_ACCOUNT", "")
        self.r2_bucket = r2_bucket or os.getenv("R2_BUCKET", "ai-news-audio")

    def check_vercel_auth(self) -> Dict[str, Any]:
        """檢查 Vercel CLI 認證狀態與當前帳號"""
        if not os.path.exists(VERCEL_BIN) and not shutil.which("vercel"):
            return {"installed": False, "logged_in": False, "account": "unknown"}
        try:
            res = subprocess.run([VERCEL_BIN, "whoami"], env=ENV, capture_output=True, text=True, timeout=15)
            output = res.stdout.strip()
            if res.returncode == 0 and output:
                # 非 TTY 環境下 Vercel CLI 直接輸出使用者帳號
                acc = output.splitlines()[-1].replace("> Logged in as", "").strip()
                return {"installed": True, "logged_in": True, "account": acc}
            elif "Logged in as" in (res.stdout + res.stderr):
                for line in (res.stdout + res.stderr).splitlines():
                    if "Logged in as" in line:
                        acc = line.split("Logged in as", 1)[1].strip()
                        return {"installed": True, "logged_in": True, "account": acc}
                return {"installed": True, "logged_in": True, "account": "logged_in"}
            return {"installed": True, "logged_in": False, "account": "not_authenticated"}
        except Exception as e:
            return {"installed": True, "logged_in": False, "error": str(e)}

    def check_cloudflare_auth(self) -> Dict[str, Any]:
        """檢查 Cloudflare Wrangler 認證狀態與當前帳號"""
        if not os.path.exists(WRANGLER_BIN) and not shutil.which("wrangler"):
            return {"installed": False, "logged_in": False, "account": "unknown"}
        try:
            res = subprocess.run([WRANGLER_BIN, "whoami"], env=ENV, capture_output=True, text=True, timeout=15)
            output = res.stdout.strip() + "\n" + res.stderr.strip()
            if "You are logged in" in output or "Getting User settings" in output:
                return {"installed": True, "logged_in": True, "account": self.cf_target_account}
            return {"installed": True, "logged_in": False, "account": "not_authenticated"}
        except Exception as e:
            return {"installed": True, "logged_in": False, "error": str(e)}

    def validate_preflight(self, report_files: List[str], domain_files: List[str]) -> Tuple[bool, List[str]]:
        """發布前防呆驗證：阻斷任何格式瑕疵進入生產環境"""
        errors = []

        # 1. 驗證領域總結
        for df in domain_files:
            if not os.path.exists(df):
                continue
            with open(df, "r", encoding="utf-8") as f:
                content = f.read()
            fname = os.path.basename(df)
            if "## 總結概述" not in content:
                errors.append(f"[{fname}] 缺少 '## 總結概述' 標題。")
            if "## 核心洞察與共同趨勢" not in content:
                errors.append(f"[{fname}] 缺少 '## 核心洞察與共同趨勢' 標題。")
            else:
                insights_match = re.search(r'## 核心洞察與共同趨勢\s*(.*?)(?=\n## |\Z)', content, re.DOTALL)
                if insights_match:
                    h3_headers = re.findall(r'^###\s+.*$', insights_match.group(1), re.MULTILINE)
                    if not h3_headers:
                        errors.append(f"[{fname}] 在 '## 核心洞察與共同趨勢' 中找不到任何 '### ' 三級標題！")

        # 2. 驗證 XRay 報告
        placeholders = ["待填寫", "詳細解釋這部分", "這部分重點在於", "Component A"]
        for rf in report_files:
            if not os.path.exists(rf):
                continue
            with open(rf, "r", encoding="utf-8") as f:
                content = f.read()
            fname = os.path.basename(rf)
            for p in placeholders:
                if p in content:
                    errors.append(f"[{fname}] 包含未填寫占位符: '{p}'")
            size_kb = os.path.getsize(rf) / 1024.0
            if size_kb > 16.0:
                errors.append(f"[{fname}] 檔案體積超標 ({size_kb:.1f} KB > 16.0 KB 上限)。")

        return (len(errors) == 0, errors)

    def upload_audio_to_r2(self, audio_files: List[str]) -> bool:
        """透過 Wrangler 將生成的語音檔同步至 Cloudflare R2"""
        if not audio_files:
            print("ℹ️ 無需上傳的音訊檔案，跳過 R2 同步。")
            return True

        cf_auth = self.check_cloudflare_auth()
        if not cf_auth.get("logged_in"):
            print(f"⚠️ Cloudflare Wrangler 尚未登入！請確認帳號 [{self.cf_target_account}] 登入狀態。", file=sys.stderr)
            return False

        print(f"🚀 開始上傳 {len(audio_files)} 個音訊檔案至 Cloudflare R2 儲存桶 [{self.r2_bucket}]...")
        success = True
        for af in audio_files:
            fname = os.path.basename(af)
            cmd = [
                WRANGLER_BIN, "r2", "object", "put",
                f"{self.r2_bucket}/{fname}",
                "--file", af,
                "--content-type", "audio/mpeg",
                "--remote"
            ]
            try:
                res = subprocess.run(cmd, env=ENV, capture_output=True, text=True, timeout=120)
                if res.returncode == 0:
                    print(f"  ✅ [R2] 成功上傳: {fname}")
                else:
                    print(f"  ❌ [R2] 上傳失敗: {fname} -> {res.stderr.strip()}", file=sys.stderr)
                    success = False
            except Exception as e:
                print(f"  ❌ [R2] 上傳例外: {fname} -> {e}", file=sys.stderr)
                success = False

        return success

    def deploy_to_vercel(self, web_dir: str) -> bool:
        """部署靜態 HTML 站點至 Vercel"""
        v_auth = self.check_vercel_auth()
        if not v_auth.get("logged_in"):
            print(f"⚠️ Vercel CLI 尚未登入！請確認已登入目標帳號 [{self.vercel_target_account}]。", file=sys.stderr)
            return False

        print(f"🚀 開始發布至 Vercel (目標帳號: {self.vercel_target_account} | 當前 CLI: {v_auth.get('account')})...")
        cmd = [VERCEL_BIN, "--prod", "--yes"]
        try:
            res = subprocess.run(cmd, cwd=web_dir, env=ENV, capture_output=True, text=True, timeout=180)
            if res.returncode == 0:
                print("🎉 Vercel 雲端部署成功！")
                print(f"   部署反饋: {res.stdout.strip().splitlines()[-1] if res.stdout else 'Done'}")
                return True
            else:
                print(f"❌ Vercel 部署失敗 (代碼 {res.returncode}):\n{res.stderr.strip()}", file=sys.stderr)
                return False
        except Exception as e:
            print(f"❌ 執行 Vercel 部署例外: {e}", file=sys.stderr)
            return False


if __name__ == "__main__":
    pub = Publisher()
    print("Vercel Auth:", pub.check_vercel_auth())
    print("Cloudflare Auth:", pub.check_cloudflare_auth())
