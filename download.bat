@echo off
echo ================================
echo    Video Downloader (yt-dlp)
echo ================================
echo.

:menu
echo Choose an option:
echo 1. Download video (Best Quality)
echo 2. Download video (1080p)
echo 3. Download video (720p)
echo 4. Download audio only (MP3)
echo 5. Download entire playlist
echo 6. Choose specific format from list
echo 7. Generic download (Any website)
echo 8. Exit
echo.

set /p choice="Enter choice (1-8): "

if "%choice%"=="1" goto best
if "%choice%"=="2" goto 1080p
if "%choice%"=="3" goto 720p
if "%choice%"=="4" goto mp3
if "%choice%"=="5" goto playlist
if "%choice%"=="6" goto customformat
if "%choice%"=="7" goto generic
if "%choice%"=="8" goto end
goto menu

:best
set /p url="Paste YouTube URL: "
echo.
echo Fetching available formats...
echo.
yt-dlp.exe -F "%url%"
echo.
echo ================================
set /p confirm="Download in BEST quality? (y/n): "
if /i "%confirm%" NEQ "y" goto menu
yt-dlp.exe -o "downloads/%%(title)s.%%(ext)s" "%url%"
goto done

:1080p
set /p url="Paste YouTube URL: "
echo.
echo Fetching available formats...
echo.
yt-dlp.exe -F "%url%"
echo.
echo ================================
set /p confirm="Download in 1080p? (y/n): "
if /i "%confirm%" NEQ "y" goto menu
yt-dlp.exe -f "bestvideo[height<=1080]+bestaudio" -o "downloads/%%(title)s.%%(ext)s" "%url%"
goto done

:720p
set /p url="Paste YouTube URL: "
echo.
echo Fetching available formats...
echo.
yt-dlp.exe -F "%url%"
echo.
echo ================================
set /p confirm="Download in 720p? (y/n): "
if /i "%confirm%" NEQ "y" goto menu
yt-dlp.exe -f "bestvideo[height<=720]+bestaudio" -o "downloads/%%(title)s.%%(ext)s" "%url%"
goto done

:mp3
set /p url="Paste YouTube URL: "
echo.
echo Fetching available formats...
echo.
yt-dlp.exe -F "%url%"
echo.
echo ================================
set /p confirm="Download audio as MP3? (y/n): "
if /i "%confirm%" NEQ "y" goto menu
yt-dlp.exe -x --audio-format mp3 -o "downloads/%%(title)s.%%(ext)s" "%url%"
goto done

:playlist
set /p url="Paste Playlist URL: "
echo.
echo Fetching playlist info...
echo.
yt-dlp.exe --flat-playlist "%url%"
echo.
echo ================================
set /p confirm="Download entire playlist? (y/n): "
if /i "%confirm%" NEQ "y" goto menu
yt-dlp.exe -o "downloads/%%(playlist)s/%%(title)s.%%(ext)s" "%url%"
goto done

:customformat
echo.
echo ================================
echo   CUSTOM FORMAT SELECTION
echo ================================
echo.
set /p url="Paste URL: "
echo.
echo Fetching available formats...
echo.
echo ================================
yt-dlp.exe -F "%url%"
echo ================================
echo.
echo FORMAT SELECTION GUIDE:
echo - For video only: Use video format ID (e.g., 137)
echo - For audio only: Use audio format ID (e.g., 140)
echo - For video + audio: Use format1+format2 (e.g., 137+140)
echo - For pre-merged: Use single ID (e.g., 22)
echo.
set /p formatcode="Enter format code (or 'b' to go back): "

if /i "%formatcode%"=="b" goto menu
if "%formatcode%"=="" goto menu

echo.
echo Selected format: %formatcode%
echo.
set /p confirm="Download with this format? (y/n): "
if /i "%confirm%" NEQ "y" goto menu

yt-dlp.exe -f "%formatcode%" -o "downloads/%%(title)s.%%(ext)s" "%url%"
goto done

:generic
echo.
echo ================================
echo   GENERIC DOWNLOAD (Any Site)
echo ================================
echo.
echo Supported sites: PornHub, Xvideos, Twitter, Instagram,
echo TikTok, Facebook, Vimeo, Dailymotion, and 2000+ more!
echo.
echo For unsupported sites: yt-dlp will try generic extraction.
echo.
set /p url="Paste video URL from ANY website: "
echo.
echo Checking if site is supported...
echo.
yt-dlp.exe --list-formats "%url%" 2>nul

if errorlevel 1 (
    echo.
    echo ⚠️  This site may not be fully supported.
    echo    yt-dlp will attempt generic extraction.
    echo.
    set /p confirm="Try downloading anyway? (y/n): "
    if /i "!confirm!" NEQ "y" goto menu
) else (
    echo.
    echo ✅ Site is supported! Available formats listed above.
    echo.
    set /p confirm="Download best quality? (y/n): "
    if /i "!confirm!" NEQ "y" goto menu
)

echo.
echo Downloading...
yt-dlp.exe --verbose -o "downloads/%%(title)s.%%(ext)s" "%url%"

if errorlevel 1 (
    echo.
    echo ❌ Download failed!
    echo.
    echo Possible reasons:
    echo - Site is not supported
    echo - Video is private/deleted
    echo - Geographic restrictions
    echo - DRM protection
    echo.
    echo Try:
    echo 1. Use browser extensions (Video DownloadHelper)
    echo 2. Screen recording (OBS Studio)
    echo 3. Check if URL is correct
    echo.
    pause
    goto menu
)

goto done

:done
echo.
echo ================================
echo Download complete!
echo Check: C:\yt-dlp\downloads\
echo ================================
echo.
pause
goto menu

:end