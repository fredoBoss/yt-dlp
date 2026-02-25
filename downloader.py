import subprocess
import sys
import os

DOWNLOAD_DIR = "downloads"


def run(cmd):
    """Run a yt-dlp command."""
    subprocess.run(cmd, shell=True)


def get_url(prompt="Paste URL: "):
    return input(f"\n{prompt}").strip()


def confirm(prompt):
    ans = input(f"{prompt} (y/n): ").strip().lower()
    return ans == "y"


def fetch_formats(url):
    print("\nFetching available formats...\n")
    print("=" * 40)
    run(f'yt-dlp -F "{url}"')
    print("=" * 40)


def ensure_downloads_dir():
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def best_quality():
    url = get_url("Paste YouTube URL: ")
    fetch_formats(url)
    if not confirm("\nDownload in BEST quality?"):
        return
    ensure_downloads_dir()
    run(f'yt-dlp -o "{DOWNLOAD_DIR}/%(title)s.%(ext)s" "{url}"')
    done()


def download_1080p():
    url = get_url("Paste YouTube URL: ")
    fetch_formats(url)
    if not confirm("\nDownload in 1080p?"):
        return
    ensure_downloads_dir()
    run(f'yt-dlp -f "bestvideo[height<=1080]+bestaudio" -o "{DOWNLOAD_DIR}/%(title)s.%(ext)s" "{url}"')
    done()


def download_720p():
    url = get_url("Paste YouTube URL: ")
    fetch_formats(url)
    if not confirm("\nDownload in 720p?"):
        return
    ensure_downloads_dir()
    run(f'yt-dlp -f "bestvideo[height<=720]+bestaudio" -o "{DOWNLOAD_DIR}/%(title)s.%(ext)s" "{url}"')
    done()


def download_mp3():
    url = get_url("Paste YouTube URL: ")
    fetch_formats(url)
    if not confirm("\nDownload audio as MP3?"):
        return
    ensure_downloads_dir()
    run(f'yt-dlp -x --audio-format mp3 -o "{DOWNLOAD_DIR}/%(title)s.%(ext)s" "{url}"')
    done()


def download_playlist():
    url = get_url("Paste Playlist URL: ")
    print("\nFetching playlist info...\n")
    run(f'yt-dlp --flat-playlist "{url}"')
    print("=" * 40)
    if not confirm("\nDownload entire playlist?"):
        return
    ensure_downloads_dir()
    run(f'yt-dlp -o "{DOWNLOAD_DIR}/%(playlist)s/%(title)s.%(ext)s" "{url}"')
    done()


def custom_format():
    print("\n" + "=" * 40)
    print("   CUSTOM FORMAT SELECTION")
    print("=" * 40)

    url = get_url("Paste URL: ")
    fetch_formats(url)

    print("\nFORMAT SELECTION GUIDE:")
    print("  - Video only  : Use video format ID (e.g., 137)")
    print("  - Audio only  : Use audio format ID (e.g., 140)")
    print("  - Video+Audio : Use format1+format2 (e.g., 137+140)")
    print("  - Pre-merged  : Use single ID (e.g., 22)")
    print()

    fmt = input("Enter format code (or 'b' to go back): ").strip()
    if fmt.lower() == "b" or fmt == "":
        return

    print(f"\nSelected format: {fmt}")
    if not confirm("Download with this format?"):
        return

    ensure_downloads_dir()
    run(f'yt-dlp -f "{fmt}" -o "{DOWNLOAD_DIR}/%(title)s.%(ext)s" "{url}"')
    done()


def generic_download():
    print("\n" + "=" * 40)
    print("   GENERIC DOWNLOAD (Any Site)")
    print("=" * 40)
    print()
    print("Supported: YouTube, Twitter, Instagram, TikTok,")
    print("Facebook, Vimeo, Dailymotion, and 2000+ more!")
    print()

    url = get_url("Paste video URL from ANY website: ")
    print("\nChecking if site is supported...\n")

    result = subprocess.run(
        f'yt-dlp --list-formats "{url}"',
        shell=True,
        capture_output=True
    )

    if result.returncode != 0:
        print("\n⚠️  This site may not be fully supported.")
        print("   yt-dlp will attempt generic extraction.\n")
        if not confirm("Try downloading anyway?"):
            return
    else:
        print(result.stdout.decode(errors="replace"))
        print("\n✅ Site is supported! Available formats listed above.\n")
        if not confirm("Download best quality?"):
            return

    ensure_downloads_dir()
    result = subprocess.run(
        f'yt-dlp --verbose -o "{DOWNLOAD_DIR}/%(title)s.%(ext)s" "{url}"',
        shell=True
    )

    if result.returncode != 0:
        print("\n❌ Download failed!")
        print("\nPossible reasons:")
        print("  - Site is not supported")
        print("  - Video is private/deleted")
        print("  - Geographic restrictions")
        print("  - DRM protection")
        print("\nAlternatives:")
        print("  1. Browser extension: Video DownloadHelper")
        print("  2. Screen record with OBS Studio")
        print("  3. Double-check the URL")
        input("\nPress Enter to return to menu...")
        return

    done()


def done():
    print("\n" + "=" * 40)
    print("  Download complete!")
    print(f"  Check your '{DOWNLOAD_DIR}/' folder")
    print("=" * 40)
    input("\nPress Enter to return to menu...")


def print_menu():
    print("\n" + "=" * 40)
    print("     Video Downloader (yt-dlp)")
    print("=" * 40)
    print()
    print("  1. Download video (Best Quality)")
    print("  2. Download video (1080p)")
    print("  3. Download video (720p)")
    print("  4. Download audio only (MP3)")
    print("  5. Download entire playlist")
    print("  6. Choose specific format from list")
    print("  7. Generic download (Any website)")
    print("  8. Exit")
    print()


def main():
    actions = {
        "1": best_quality,
        "2": download_1080p,
        "3": download_720p,
        "4": download_mp3,
        "5": download_playlist,
        "6": custom_format,
        "7": generic_download,
    }

    while True:
        print_menu()
        choice = input("Enter choice (1-8): ").strip()

        if choice == "8":
            print("\nGoodbye!\n")
            sys.exit(0)
        elif choice in actions:
            actions[choice]()
        else:
            print("\nInvalid choice. Please enter 1-8.")


if __name__ == "__main__":
    main()