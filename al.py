import subprocess
import sys
import os
import time
import tempfile
import threading

url = sys.argv[1] if len(sys.argv) > 1 else input("Link: ").strip()

tmpfile = os.path.join(tempfile.gettempdir(), "autolofi.ts")
if os.path.exists(tmpfile):
    os.remove(tmpfile)

# Download stream ke disk terus-menerus
ytdlp = subprocess.Popen([
    "yt-dlp.exe", "-f", "91/92/worst",
    "--js-runtimes", r"node:C:\Program Files\nodejs\node.exe",
    "--downloader", "ffmpeg",
    "--hls-use-mpegts",
    "--no-part",
    "-q", "-o", tmpfile, url
])

# Tunggu hingga ~5 detik data ada di disk (269kbps = ~168KB per 5 detik)
PRE_BUFFER = 336 * 1024
print("Buffering...", flush=True)
while True:
    try:
        if os.path.getsize(tmpfile) >= PRE_BUFFER:
            break
    except FileNotFoundError:
        pass
    time.sleep(0.1)

print("Playing.", flush=True)
ffplay = subprocess.Popen(
    ["ffplay", "-nodisp", "-vn", "-f", "mpegts", "-i", "pipe:0"],
    stdin=subprocess.PIPE
)

def feed():
    with open(tmpfile, "rb") as f:
        while ffplay.poll() is None:
            chunk = f.read(32768)
            if chunk:
                try:
                    ffplay.stdin.write(chunk)
                except OSError:
                    break
            else:
                time.sleep(0.005)

threading.Thread(target=feed, daemon=True).start()

try:
    ffplay.wait()
finally:
    ytdlp.terminate()
    try:
        os.remove(tmpfile)
    except OSError:
        pass
