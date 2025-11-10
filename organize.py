import os
import shutil
import argparse
import logging
from pathlib import Path
from tqdm import tqdm

# Define file type categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Audio": [".mp3", ".wav", ".m4a"],
    "Video": [".mp4", ".mov", ".avi", ".mkv"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
}

EXCLUDED_FILES = {"organizer.log", "organize.py"}  # 🧠 files we don’t move

def setup_logger(folder):
    log_file = Path(folder) / "organizer.log"
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
    return log_file

def organize_folder(folder_path):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print(f"❌ The folder '{folder}' does not exist.")
        return

    log_file = setup_logger(folder)
    print(f"📁 Organizing files in: {folder.resolve()}")
    print(f"🪵 Log file: {log_file.name}")

    files = [f for f in folder.iterdir() if f.is_file() and f.name not in EXCLUDED_FILES]

    for file in tqdm(files, desc="Processing files", unit="file"):
        moved = False
        for category, extensions in FILE_TYPES.items():
            if file.suffix.lower() in extensions:
                target_dir = folder / category
                target_dir.mkdir(exist_ok=True)

                destination = target_dir / file.name
                if destination.exists():
                    logging.warning(f"Skipped duplicate: {file.name}")
                    continue

                shutil.move(str(file), destination)
                logging.info(f"Moved {file.name} → {category}/")
                moved = True
                break

        if not moved:
            other_dir = folder / "Others"
            other_dir.mkdir(exist_ok=True)
            destination = other_dir / file.name
            if not destination.exists():
                shutil.move(str(file), destination)
                logging.info(f"Moved {file.name} → Others/")
            else:
                logging.warning(f"Skipped duplicate: {file.name}")

    print("🎉 Organization complete! Check organizer.log for details.")

def main():
    parser = argparse.ArgumentParser(description="Organize files in a folder by type.")
    parser.add_argument("--path", required=True, help="Path to the folder to organize")
    args = parser.parse_args()

    organize_folder(args.path)

if __name__ == "__main__":
    main()
