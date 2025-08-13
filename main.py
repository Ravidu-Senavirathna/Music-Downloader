import os
import yt_dlp
import sys

def download_single_audio(url, output_path='%(title)s.%(ext)s'):
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': output_path,
        'noplaylist': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': False,
        'no_warnings': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Starting download for: {url}")
            ydl.download([url])
            print("Download completed successfully!")

    except Exception as e:
        print(f"An error occurred: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    print("--- YouTube Music Audio Downloader ---")
    url = input("Enter the YouTube/YouTube Music URL: ").strip()
    if not url:
        print("URL cannot be empty.")
        sys.exit(1)
        
    output_folder = input("Enter output folder name (default: downloads): ").strip()
    if not output_folder:
        output_folder = "downloads"
        
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        
    output_path = os.path.join(output_folder, '%(title)s.%(ext)s')
    
    download_single_audio(url, output_path)
