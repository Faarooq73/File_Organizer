# 🧰 Auto File Organizer (Python CLI Tool)

A simple and efficient **Python command-line tool** that organizes files in a chosen folder into subfolders based on their file types (images, documents, videos, etc.).  
Built as part of my personal software engineering portfolio.

---

## 🚀 Features
- Automatically sorts files by type (Images, Documents, Audio, Video, Archives)
- Creates folders dynamically if they don’t exist
- Skips duplicates to prevent overwriting
- Displays a **progress bar** with `tqdm`
- Logs all actions to `organizer.log`
- Simple command-line usage with `--path` argument

---

## 🧩 Example Usage

```bash
python organize.py --path "C:/Users/YourName/Downloads"
