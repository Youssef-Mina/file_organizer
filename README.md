# 📂 File Organizer

A simple Python automation script that organizes files in a folder into categorized subfolders based on their file extensions.

## ✨ Features

* Organizes files automatically into categories:

  * Images
  * Videos
  * Audios
  * Documents
* Creates folders automatically if they do not already exist.
* Moves unknown file types to an **Others** folder.
* Skips directories to avoid processing folders as files.
* Displays informative messages while organizing files.

## 🛠️ Built With

* Python 3
* `os` module
* `shutil` module

## 📁 Supported File Types

| Category  | Extensions                      |
| --------- | ------------------------------- |
| Images    | `.jpg`, `.png`, `.jpeg`, `.gif` |
| Videos    | `.mp4`, `.mkv`                  |
| Audios    | `.mp3`, `.wav`                  |
| Documents | `.pdf`, `.docx`, `.txt`         |

## 🚀 How to Run

1. Clone this repository:

```bash
git clone https://github.com/your-username/file-organizer.git
```

2. Navigate to the project directory:

```bash
cd file-organizer
```

3. Run the script:

```bash
python file_organizer.py
```

4. Enter the path of the folder you want to organize when prompted.

Example:

```text
Enter Folder Path: D:\Downloads
```

## 📸 Example

Before:

```text
Downloads/
├── photo.jpg
├── report.pdf
├── song.mp3
├── movie.mp4
├── archive.zip
```

After:

```text
Downloads/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── report.pdf
├── Audios/
│   └── song.mp3
├── Videos/
│   └── movie.mp4
├── Others/
│   └── archive.zip
```

## 🎯 Future Improvements

* Add support for more file types.
* Add a graphical user interface (GUI).
* Allow users to define custom categories.
* Generate a log file containing all moved files.

## 👨‍💻 Author

**Youssef Minaa**

---

This project was created as part of my Python learning journey and to practice file handling and automation using Python.
