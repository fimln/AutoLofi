# AutoLofi

Listen to YouTube live streams (audio only) directly from the terminal, without opening a browser.

## Requirements

- Python 3.x (to run from source) or use the pre-built `al.exe`
- [ffmpeg](https://ffmpeg.org/download.html) installed and available in PATH
- [Node.js](https://nodejs.org/) installed at `C:\Program Files\nodejs\node.exe`
- [yt-dlp](https://github.com/yt-dlp/yt-dlp/releases) — place `yt-dlp.exe` in the same directory as the script

## Usage

```powershell
# From source
python al.py <youtube_live_url>

# Or with the compiled executable
al.exe <youtube_live_url>
```

Example:

```powershell
al.exe https://www.youtube.com/watch?v=jfKfPfyJRdk
```

If no URL is provided, the script will prompt for one.

## How It Works

1. yt-dlp downloads the HLS live stream continuously to a temporary file on disk
2. The script waits until ~10 seconds of audio is buffered locally
3. A background thread feeds the buffered data into ffplay for audio-only playback
4. The temporary file is deleted when playback ends

## Building from Source

```powershell
pip install pyinstaller
python -m PyInstaller --onefile al.py
# Output: dist\al.exe
```

## Legal Disclaimer

This tool is intended for **personal, non-commercial use only**.

- It interacts with YouTube via [yt-dlp](https://github.com/yt-dlp/yt-dlp), a third-party tool
- Streaming or downloading content from YouTube may be subject to [YouTube's Terms of Service](https://www.youtube.com/t/terms), specifically Section 5, which restricts unauthorized access to and downloading of content
- This tool does **not** store, archive, or redistribute any content — the temporary buffer file is deleted immediately after playback ends
- Users are solely responsible for ensuring their use of this tool complies with applicable terms of service, copyright law, and local regulations
- The author assumes no liability for misuse

Only use this tool to access content you have the right to access, such as your own streams, streams with explicit permission granted, or content under a suitable Creative Commons or open license.
