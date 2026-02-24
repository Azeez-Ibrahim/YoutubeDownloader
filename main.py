import yt_dlp
import os

# Download folder
DOWNLOAD_FOLDER = "/Users/abdul-azeez/Downloads/YouTubeDownload"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

def download_videos(url):
    # First, check if the URL is a playlist
    ydl_opts_check = {
        'quiet': True,
        'extract_flat': True,
        'skip_download': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts_check) as ydl:
        info = ydl.extract_info(url, download=False)
        is_playlist = 'entries' in info  # If it has 'entries', it's a playlist

    # Set output template based on type
    if is_playlist:
        outtmpl = os.path.join(DOWNLOAD_FOLDER, '%(playlist_index)s - %(title)s.%(ext)s')
    else:
        outtmpl = os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s')

    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': outtmpl,
        'remote_components': ['ejs:github'],  # JS challenge solver
        'noplaylist': False,
        'progress_hooks': [
            lambda d: print(f"{d['filename']} - {d['status']}")
            if d['status'] in ['downloading','finished'] else None
        ]
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    url = input("Enter YouTube video or playlist URL: ")
    download_videos(url)
    print(f"All downloads saved in: {DOWNLOAD_FOLDER}")