# YouTube Video & Playlist Downloader

A Python-based YouTube downloader built using `yt-dlp` and managed with `uv`.

This tool supports:

- ✅ Single video downloads
- ✅ Full playlist downloads
- ✅ Automatic numbering for playlists
- ✅ Clean naming for single videos (no numbering)
- ✅ Automatic folder creation
- ✅ Best quality video + audio merging

---

## 🚀 Features

- Downloads highest available quality
- Detects playlist vs single video automatically
- Saves all files in one configured folder
- Automatically creates download directory if it does not exist
- Uses modern Python project management via `uv`

---

## 📦 Requirements

### 1️⃣ Python

Python >= 3.12

Check your version:

```bash
python --version
```

---

### 2️⃣ Install `uv`

This project uses `uv` for dependency management.

Install `uv`:

#### macOS / Linux
```bash
curl -Ls https://astral.sh/uv/install.sh | sh
```

#### Windows (PowerShell)
```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

Verify installation:

```bash
uv --version
```

---

### 3️⃣ Install Project Dependencies

Inside the project folder:

```bash
uv sync
```

This installs all dependencies from `pyproject.toml`.

---

## ⚠️ System Dependencies (IMPORTANT)

This project requires:

### 🔹 Deno (for YouTube JS challenge solving)

Install on macOS:

```bash
brew install deno
```

Verify:

```bash
deno --version
```

---

### 🔹 FFmpeg (for merging video + audio)

Install on macOS:

```bash
brew install ffmpeg
```

Verify:

```bash
ffmpeg -version
```

Without FFmpeg, highest quality formats will not merge properly.

---

## ▶️ How to Run

```bash
uv run python main.py
```

Then paste:

- A single YouTube video URL
- OR a YouTube playlist URL

---

## 📁 Changing the Download Folder

Open `main.py` and modify:

```python
DOWNLOAD_FOLDER = "/Users/abdul-azeez/Downloads/YouTubeDownload"
```

Replace it with your preferred directory:

Example:

```python
DOWNLOAD_FOLDER = "/Users/yourname/Videos"
```

The folder will be created automatically if it does not exist.

---

## 📂 Output Behavior

### Single Video:
```
VideoTitle.mp4
```

### Playlist:
```
1 - FirstVideo.mp4
2 - SecondVideo.mp4
3 - ThirdVideo.mp4
```

---

## 🧠 How It Works

- Uses `yt-dlp` for downloading
- Uses `remote_components=['ejs:github']` to solve YouTube JS challenges
- Detects if URL is a playlist before downloading
- Dynamically adjusts file naming format

---

## ⚖️ Disclaimer

This tool is for educational purposes only.

Please respect YouTube's Terms of Service and only download content you have rights to access.

---

## 🛠 Tech Stack

- Python 3.12+
- yt-dlp
- uv (package manager)
- Deno
- FFmpeg

---

## 📌 Future Improvements

- CLI arguments instead of input()
- GUI (Streamlit)
- Audio-only mode
- Progress bar enhancement
- Docker support

---

## 👨‍💻 Author

Abdul-Azeez Jelili-Ibrahim