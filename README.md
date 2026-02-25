# yt-dlp
# 🎬 Video Downloader (yt-dlp)

A terminal-based video downloader that supports YouTube, TikTok, Twitter, Instagram, Vimeo, and 2000+ other sites.

---

## 📋 Requirements

### 1. Python 3.7+

Download from https://www.python.org/downloads/

Verify it's installed:
```bash
python --version
```

---

### 2. yt-dlp (Python package)

Install via pip:
```bash
pip install yt-dlp
```

This is the only Python dependency and is listed in `requirements.txt`.

---

### 3. FFmpeg ⚠️ (Required — NOT a Python package)

FFmpeg is needed for:
- Merging video + audio (1080p, 720p downloads)
- Converting to MP3
- Any format that requires post-processing

**FFmpeg is NOT installed via pip.** You must install it separately:

#### Windows
1. Download from https://ffmpeg.org/download.html (get the "Full" build)
2. Extract the zip file (e.g., to `C:\ffmpeg`)
3. Add `C:\ffmpeg\bin` to your system **PATH**:
   - Search "Environment Variables" in Start Menu
   - Under "System Variables", find `Path` → Edit → New
   - Add `C:\ffmpeg\bin`
4. Restart your terminal and verify:
```bash
ffmpeg -version
```

#### macOS
```bash
brew install ffmpeg
```
(requires [Homebrew](https://brew.sh))

#### Linux (Ubuntu/Debian)
```bash
sudo apt update && sudo apt install ffmpeg
```

---

## 🚀 Installation

```bash
# 1. Clone the repo
git clone https://github.com/your-username/yt-dlp-downloader.git
cd yt-dlp-downloader

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Make sure FFmpeg is installed (see above)
```

---

## ▶️ Usage

```bash
python downloader.py
```

You'll see an interactive menu:

```
========================================
     Video Downloader (yt-dlp)
========================================

  1. Download video (Best Quality)
  2. Download video (1080p)
  3. Download video (720p)
  4. Download audio only (MP3)
  5. Download entire playlist
  6. Choose specific format from list
  7. Generic download (Any website)
  8. Exit
```

All downloads are saved to a `downloads/` folder in the same directory.

---

## 🌐 Supported Sites

yt-dlp supports 2000+ sites including:

- YouTube
- Twitter / X
- Instagram
- TikTok
- Facebook
- Vimeo
- Dailymotion
- Twitch
- Reddit
- And many more → https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md

---

## ❓ Troubleshooting

| Problem | Fix |
|---|---|
| `yt-dlp: command not found` | Run `pip install yt-dlp` |
| `ffmpeg not found` | Install FFmpeg and add it to PATH (see above) |
| Video downloads but no audio | FFmpeg is missing or not in PATH |
| Download fails with error | Video may be private, deleted, or region-locked |
| `pip` not found | Use `pip3` instead, or reinstall Python with PATH option checked |

---

## 📁 Project Structure

```
yt-dlp-downloader/
├── downloader.py       # Main script
├── requirements.txt    # Python dependencies (yt-dlp)
├── README.md           # This file
└── downloads/          # Created automatically on first download
```

---

## 📝 License

MIT — use freely.