#!/usr/bin/env python3
"""
YouTube 逐字稿擷取模組 (YouTube Transcript Extractor)
支援多語系優先順序、人工字幕與自動生成字幕切換、時間戳格式化
"""

import sys
from typing import Optional, Dict, Any, List
from youtube_transcript_api import YouTubeTranscriptApi
import yt_dlp


class YouTubeTranscriber:
    def __init__(self, preferred_languages: Optional[List[str]] = None,
                 browser: Optional[str] = None, cookies_file: Optional[str] = None):
        self.browser = browser
        self.cookies_file = cookies_file
        if preferred_languages is None:
            # 優先繁體中文、通用中文、英文
            self.preferred_languages = [
                'zh-TW', 'zh-Hant', 'zh-HK', 'zh', 'zh-Hans', 'zh-CN', 'en', 'en-US'
            ]
        else:
            self.preferred_languages = preferred_languages
        self.api = YouTubeTranscriptApi()

    @staticmethod
    def _format_timestamp(seconds: float) -> str:
        """將秒數轉為 [MM:SS] 或 [HH:MM:SS]"""
        hrs = int(seconds // 3600)
        mins = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        if hrs > 0:
            return f"[{hrs:02d}:{mins:02d}:{secs:02d}]"
        return f"[{mins:02d}:{secs:02d}]"

    def fetch(self, video_id: str) -> Optional[Dict[str, Any]]:
        """
        嘗試取得指定影片的逐字稿
        返回:
          {
             'video_id': str,
             'language': str,
             'language_code': str,
             'is_generated': bool,
             'formatted_text': str,   # 帶時間戳的文字
             'plain_text': str,       # 純文字
             'snippets': list
          }
        """
        # 1. 嘗試透過 YouTubeTranscriptApi 取得
        try:
            transcript_list = self.api.list(video_id)
            selected_transcript = None

            # 優先搜尋指定語言 (先找人工字幕，再找自動生成字幕)
            try:
                selected_transcript = transcript_list.find_manually_created_transcript(self.preferred_languages)
            except Exception:
                try:
                    selected_transcript = transcript_list.find_generated_transcript(self.preferred_languages)
                except Exception:
                    pass

            # 若仍未找到，嘗試取得清單中的第一個可用字幕
            if not selected_transcript:
                for t in transcript_list:
                    selected_transcript = t
                    break

            if selected_transcript:
                fetched = selected_transcript.fetch()
                raw_data = fetched.to_raw_data()
                
                formatted_lines = []
                plain_lines = []
                for item in raw_data:
                    ts = self._format_timestamp(item['start'])
                    text = item['text'].replace('\n', ' ').strip()
                    if text:
                        formatted_lines.append(f"{ts} {text}")
                        plain_lines.append(text)

                return {
                    'video_id': video_id,
                    'language': selected_transcript.language,
                    'language_code': selected_transcript.language_code,
                    'is_generated': selected_transcript.is_generated,
                    'formatted_text': "\n".join(formatted_lines),
                    'plain_text': " ".join(plain_lines),
                    'snippets': raw_data
                }
        except Exception as e:
            print(f"⚠️ youtube-transcript-api 擷取失敗 ({video_id}): {e}", file=sys.stderr)

        # 2. 若字幕 API 失敗，自動啟用音訊下載與語音辨識 Fallback (Whisper)
        print("🎙️ YouTube 未提供字幕，正在啟動音訊下載與 Whisper 語音辨識 Fallback...", file=sys.stderr)
        return self._transcribe_audio_fallback(video_id)

    def _transcribe_audio_fallback(self, video_id: str) -> Optional[Dict[str, Any]]:
        """
        當 YouTube 完全無字幕時：
        1. 使用 yt-dlp 下載音訊 (mp3)
        2. 使用 mlx-whisper (Apple Silicon 硬體加速) 進行語音轉文字
        3. 自動清除暫存音訊檔
        """
        import os
        import tempfile

        temp_dir = tempfile.gettempdir()
        audio_path = os.path.join(temp_dir, f"{video_id}.mp3")

        # 1. 下載音訊
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '128',
            }],
            'outtmpl': os.path.join(temp_dir, f"{video_id}.%(ext)s"),
            'quiet': True,
            'no_warnings': True,
        }
        if self.cookies_file and os.path.exists(self.cookies_file):
            ydl_opts['cookiefile'] = os.path.abspath(self.cookies_file)
        elif self.browser:
            ydl_opts['cookiesfrombrowser'] = (self.browser.lower(),)
        try:
            print(f"📥 正在下載音訊串流 ({video_id})...", file=sys.stderr)
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([f"https://www.youtube.com/watch?v={video_id}"])

            if not os.path.exists(audio_path):
                print(f"❌ 音訊下載失敗，未找到檔案: {audio_path}", file=sys.stderr)
                return None

            # 2. 呼叫 mlx-whisper 轉錄
            print(f"🧠 正在以 mlx-whisper (Apple Silicon 加速) 進行語音轉錄...", file=sys.stderr)
            import mlx_whisper
            res = mlx_whisper.transcribe(
                audio_path,
                path_or_hf_repo="mlx-community/whisper-tiny"
            )

            segments = res.get("segments", [])
            formatted_lines = []
            plain_lines = []

            for seg in segments:
                ts = self._format_timestamp(seg.get('start', 0))
                text = seg.get('text', '').strip()
                if text:
                    formatted_lines.append(f"{ts} {text}")
                    plain_lines.append(text)

            detected_lang = res.get("language", "zh")
            print(f"✅ Whisper 語音轉錄完成！總片段: {len(segments)} | 偵測語言: {detected_lang}", file=sys.stderr)

            return {
                'video_id': video_id,
                'language': f"Speech2Text ({detected_lang})",
                'language_code': detected_lang,
                'is_generated': True,
                'formatted_text': "\n".join(formatted_lines),
                'plain_text': " ".join(plain_lines),
                'snippets': segments
            }
        except Exception as e:
            print(f"❌ 語音辨識 Fallback 執行失敗: {e}", file=sys.stderr)
            return None
        finally:
            if os.path.exists(audio_path):
                try:
                    os.remove(audio_path)
                except Exception:
                    pass


if __name__ == "__main__":
    if len(sys.argv) > 1:
        vid = sys.argv[1]
        t = YouTubeTranscriber()
        res = t.fetch(vid)
        if res:
            print(f"✅ 取得字幕成功！語言: {res['language']} (自動生成: {res['is_generated']})")
            print("--- 逐字稿預覽 (前 5 行) ---")
            lines = res['formatted_text'].splitlines()
            for l in lines[:5]:
                print(l)
            print(f"... 總計 {len(lines)} 行。")
        else:
            print(f"❌ 無法取得字幕: {vid}")
    else:
        print("用法: python3 yt_transcriber.py <video_id>")
