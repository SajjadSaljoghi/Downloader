# 📥 PySide6 File Downloader

![File Downloader Screenshot](screenshot/image-3.png)
![File Downloader Screenshot](screenshot/image-1.png)
![File Downloader Screenshot](screenshot/image-2.png)

## 🧩 Overview

A simple and lightweight file downloader application built with Python and PySide6.
The user enters a URL, chooses a download path, and the app downloads the file while showing real-time progress.

---

## ✨ Features

* 📡 Download any file from a direct URL

* 📁 Select custom download directory

* 📊 Live download progress (percentage)

* ✔️ Success message when download completes

* 🪟 Built with PySide6 and Qt Designer

---

# 🪶 How It Works

User enters the file URL

User selects the download directory

App sends a QNetworkRequest using QNetworkAccessManager

downloadProgress updates the UI in real time

File is saved in the selected path when finished

UI shows “Successfully Downloaded” when done

---

## 📦 Installation & Running

1. Install dependencies:

   ```bash
   pip install PySide6
   ```
2. Run the app:

   ```bash
   python main.py
   ```

---

## 🚧 Project Status / Roadmap

 * Basic downloading

 * Progress indicator

 * Add cancel button

 * Add speed indicator

 * Support for multiple downloads

 * Dark mode UI

---

## 👨‍💻 Author

Created with ❤️ by **Sajjad Saljoghi**
