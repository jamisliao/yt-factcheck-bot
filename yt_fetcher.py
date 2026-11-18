#!/usr/bin/env python3
"""
YouTube 影片與播放清單擷取模組 (YouTube Fetcher)
支援解析播放清單 (Playlist)、頻道 (Channel)、或單一影片網址
"""

import os
import sys
import re
from typing import List, Dict, Any, Optional
import yt_dlp


class YouTubeFetcher:
    def __init__(self, browser: Optional[str] = None, cookies_file: Optional[str] = None):
        self.browser = browser
        self.cookies_file = cookies_file
        self.ydl_opts = {
            'extract_flat': True,
            'skip_download': True,
            'quiet': True,
            'no_warnings': True,
        }
        if cookies_file and os.path.exists(cookies_file):
            self.ydl_opts['cookiefile'] = os.path.abspath(cookies_file)
        elif browser:
            if ":" in browser:
                b_name, b_profile = browser.split(":", 1)
                self.ydl_opts['cookiesfrombrowser'] = (b_name.lower().strip(), b_profile.strip(), None, None)
            else:
                self.ydl_opts['cookiesfrombrowser'] = (browser.lower().strip(),)

    @staticmethod
    def resolve_playlist_shortcut(playlist_url_or_key: str) -> str:
        """支援常用收藏清單簡寫 (WL=稍後觀看, LL=喜歡的影片, playlists=所有清單)"""
        key = playlist_url_or_key.strip()
        shortcuts = {
            "WL": "https://www.youtube.com/playlist?list=WL",
            "watch_later": "https://www.youtube.com/playlist?list=WL",
            "稍後觀看": "https://www.youtube.com/playlist?list=WL",
            "LL": "https://www.youtube.com/playlist?list=LL",
            "liked": "https://www.youtube.com/playlist?list=LL",
            "喜歡的影片": "https://www.youtube.com/playlist?list=LL",
            "playlists": "https://www.youtube.com/feed/playlists",
        }
        if key in shortcuts:
            return shortcuts[key]
        if re.match(r'^(PL|UU|FL|RD|OL|WL|LL)[0-9A-Za-z_-]+$', key):
            return f"https://www.youtube.com/playlist?list={key}"
        return key

    @staticmethod
    def extract_video_id(url_or_id: str) -> Optional[str]:
        """從各種格式的 YouTube URL 或 ID 萃取標準 video_id"""
        url_or_id = url_or_id.strip()
        if len(url_or_id) == 11 and re.match(r'^[a-zA-Z0-9_-]{11}$', url_or_id):
            return url_or_id
        
        patterns = [
            r'(?:v=|\/)([0-9A-Za-z_-]{11}).*',
            r'youtu\.be\/([0-9A-Za-z_-]{11})',
            r'youtube\.com\/shorts\/([0-9A-Za-z_-]{11})'
        ]
        for p in patterns:
            match = re.search(p, url_or_id)
            if match:
                return match.group(1)
        return None

    def get_single_video_info(self, url_or_id: str) -> Optional[Dict[str, Any]]:
        """取得單一影片的詳細資訊"""
        vid = self.extract_video_id(url_or_id)
        target_url = f"https://www.youtube.com/watch?v={vid}" if vid else url_or_id

        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info(target_url, download=False)
                if not info:
                    return None
                return {
                    'id': info.get('id', vid or ''),
                    'title': info.get('title', 'Unknown Title'),
                    'url': f"https://www.youtube.com/watch?v={info.get('id', vid)}",
                    'uploader': info.get('uploader') or info.get('channel', 'Unknown Uploader'),
                    'duration': info.get('duration', 0),
                    'upload_date': info.get('upload_date', ''),
                    'description': info.get('description', '')[:500]
                }
        except Exception as e:
            print(f"⚠️ 取得影片資訊失敗 ({url_or_id}): {e}", file=sys.stderr)
            return None

    def get_playlist_videos(self, playlist_url: str, limit: Optional[int] = None) -> List[Dict[str, Any]]:
        """
        取得播放清單中的所有影片基本資料
        :param playlist_url: 播放清單網址或簡寫 (WL, LL, PL...)
        :param limit: 最多擷取幾部影片 (None 表示全部)
        """
        playlist_url = self.resolve_playlist_shortcut(playlist_url)
        videos = []
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info(playlist_url, download=False)
                if not info:
                    return []
                
                # 若傳入的是單部影片而非清單
                if 'entries' not in info:
                    single = self.get_single_video_info(playlist_url)
                    return [single] if single else []

                entries = info.get('entries') or []
                for entry in entries:
                    if not entry:
                        continue
                    vid = entry.get('id')
                    if not vid:
                        continue
                    videos.append({
                        'id': vid,
                        'title': entry.get('title', 'Unknown Title'),
                        'url': f"https://www.youtube.com/watch?v={vid}",
                        'uploader': entry.get('uploader') or entry.get('channel', 'Unknown Uploader'),
                        'duration': entry.get('duration', 0),
                        'upload_date': entry.get('upload_date', ''),
                        'description': (entry.get('description') or '')[:300]
                    })
                    if limit and len(videos) >= limit:
                        break
        except Exception as e:
            err_msg = str(e)
            if "could not find" in err_msg and "cookies database" in err_msg:
                print(f"⚠️ [Cookie 權限提醒] 無法直接讀取 {self.browser} 的 Cookie 資料庫。\n"
                      f"   原因: macOS 隱私權保護 (TCC) 預設禁止終端機直接讀取瀏覽器私有目錄。\n"
                      f"   解法 1: 至「系統設定 ➔ 隱私權與安全性 ➔ 完全取用磁碟 (Full Disk Access)」加入您所使用的 Terminal / 應用程式。\n"
                      f"   解法 2: 在 Edge 安裝擴充套件 (如 Get cookies.txt LOCALLY) 匯出 cookies.txt，並加上 `--cookies cookies.txt` 參數！",
                      file=sys.stderr)
            elif "This playlist is private" in err_msg:
                print(f"⚠️ [清單權限錯誤] 此播放清單為私人清單。請加上 `--browser edge` 或 `--cookies <file>` 參數以授權存取！", file=sys.stderr)
            else:
                print(f"⚠️ 解析播放清單失敗 ({playlist_url}): {e}", file=sys.stderr)
        return videos

    def discover_user_playlists(self) -> List[Dict[str, Any]]:
        """自動掃描帳號下所有的收藏播放清單 (需配合 --browser edge 或 --cookies)"""
        playlists = [
            {"id": "WL", "title": "稍後觀看 (Watch Later)", "url": "https://www.youtube.com/playlist?list=WL"},
            {"id": "LL", "title": "喜歡的影片 (Liked Videos)", "url": "https://www.youtube.com/playlist?list=LL"},
        ]
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                info = ydl.extract_info("https://www.youtube.com/feed/playlists", download=False)
                if info and 'entries' in info:
                    for entry in (info.get('entries') or []):
                        if not entry:
                            continue
                        pid = entry.get('id') or ''
                        title = entry.get('title') or '未命名清單'
                        url = entry.get('url') or f"https://www.youtube.com/playlist?list={pid}"
                        if pid and not any(p['id'] == pid for p in playlists):
                            playlists.append({
                                "id": pid,
                                "title": title,
                                "url": url
                            })
        except Exception as e:
            print(f"⚠️ 探索帳號播放清單失敗: {e}", file=sys.stderr)
        return playlists


if __name__ == "__main__":
    fetcher = YouTubeFetcher()
    if len(sys.argv) > 1:
        target = sys.argv[1]
        print(f"🔍 正在解析目標: {target} ...")
        res = fetcher.get_playlist_videos(target, limit=5)
        print(f"✅ 取得 {len(res)} 部影片:")
        for idx, v in enumerate(res, 1):
            print(f"  {idx}. [{v['id']}] {v['title']} (頻道: {v['uploader']})")
    else:
        print("用法: python3 yt_fetcher.py <playlist_url_or_video_url>")
