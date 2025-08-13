# YouTube Music Audio Downloader

A simple, interactive Python script to easily download high-quality audio (MP3) from YouTube and YouTube Music URLs. It handles extracting the audio track and saving it to a folder of your choice.

## Prerequisites

Before running the script, ensure you have the following installed on your system:

1. **Python 3.6+**: You can download it from [python.org](https://www.python.org/downloads/).
2. **FFmpeg**: Required to convert the downloaded audio into MP3 format. 
   - **Windows**: Install via winget (`winget install ffmpeg`) or download from [the official site](https://ffmpeg.org/download.html#build-windows). Make sure FFmpeg is added to your system's PATH.
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt install ffmpeg`

## Setup

1. Open your terminal and navigate to the project directory:
   ```bash
   cd Music-Downloader
   ```
2. **Install the required Python packages**:
   ```bash
   pip install -r requirements.txt
   ```

## Example Guide

To download a song, simply run the `main.py` script and follow the interactive prompts.

**Step 1:** Run the script in your terminal:
```bash
python main.py
```

**Step 2:** Paste the YouTube or YouTube Music URL when prompted:
```text
--- YouTube Music Audio Downloader ---
Enter the YouTube/YouTube Music URL: https://music.youtube.com/watch?v=heb1jkNWCyM
```

**Step 3:** Choose an output folder (or press Enter to use the default `downloads` folder):
```text
Enter output folder name (default: downloads): 
```

**Step 4:** Wait for the download and conversion to complete!
```text
Starting download for: https://music.youtube.com/watch?v=heb1jkNWCyM
[youtube] Extracting URL: https://music.youtube.com/watch?v=heb1jkNWCyM 
...
[download] 100% of 3.22MiB in 00:00:01 at 2.12MiB/s
[ExtractAudio] Destination: downloads\bye (slowed).mp3 
Download completed successfully!
```

The song will now be available as an MP3 file in your chosen output directory!
