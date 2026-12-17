# File Organizer

A small Python automation script that sorts the files in a folder into categorized subfolders by file extension.

## Features

- Sorts files into **Images**, **Videos**, **Audios** and **Documents**
- Creates the category folders automatically if they don't exist
- Moves unknown file types into an **Others** folder
- Skips directories so only files are moved
- Prints a message for each file it moves

## Built with

- Python 3
- `os` and `shutil` (standard library only, nothing to install)

## Supported file types

| Category | Extensions |
| --- | --- |
| Images | `.jpg`, `.png`, `.jpeg`, `.gif` |
| Videos | `.mp4`, `.mkv` |
| Audios | `.mp3`, `.wav` |
| Documents | `.pdf`, `.docx`, `.txt` |

## How to run

```bash
git clone https://github.com/Youssef-Mina/file_organizer.git
cd file_organizer
python file_organizer.py
```

Enter the path of the folder to organize when asked, for example:

```
Enter Folder Path: D:\Downloads
```

## Example

Before:

```
Downloads/
├── photo.jpg
├── report.pdf
├── song.mp3
├── movie.mp4
└── archive.zip
```

After:

```
Downloads/
├── Images/
│   └── photo.jpg
├── Documents/
│   └── report.pdf
├── Audios/
│   └── song.mp3
├── Videos/
│   └── movie.mp4
└── Others/
    └── archive.zip
```

> **Tip:** try it on a copy of a folder first. The script moves files, so it changes the original folder.

## Ideas for improvement

- Add support for more file types (for example `.zip`, `.pptx`, `.xlsx`)
- Match extensions case-insensitively (today `.JPG` is not recognised and goes to Others)
- Let users define their own categories
- Add a `--dry-run` option that shows what would move without moving anything
- Write a log file of every move, so a mistake can be undone
- Add a simple GUI

## Author

Youssef Mina, [GitHub](https://github.com/Youssef-Mina). Built to practice file handling and automation in Python.
