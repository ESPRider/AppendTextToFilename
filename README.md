File Renamer Tool 🛠️
A simple, user-friendly Python script to batch-add text to filenames in a folder — either as a prefix (front) or suffix (end, before the extension). No command line needed!
Perfect for quickly organizing:

Photos (e.g., add 2025-Vacation- to hundreds of images)
Documents (e.g., append _FINAL or _v2)
Backups, invoices, school assignments, client deliverables... you name it!

Features

Graphical interface (no terminal required)
Select any folder with a single click
Choose what text to add
Add to the beginning or end of the filename (extension stays untouched)
Safe: skips files that would cause overwrites
Shows clear feedback on what was renamed/skipped
Works on Windows, macOS, and Linux
100% free and open source

Demo
Before:
textphoto.jpg
vacation1.png
report.docx
After adding 2025_ to the front:
text2025_photo.jpg
2025_vacation1.png
2025_report.docx
After adding _backup to the end:
textphoto_backup.jpg
vacation1_backup.png
report_backup.docx
How to Use

Make sure you have Python 3 installed (most computers already do).
Download from python.org if needed.
Download the script:
Click the green Code button → Download ZIP, or
Just download rename_files.py

Double-click rename_files.py (or run it via terminal: python rename_files.py)
Follow the pop-ups:
Choose the folder containing files
Enter the text you want to add (e.g., _v2, 2025-, ClientName_)
Type 1 for front or 2 for end
Confirm → done!


That’s it! Hundreds of files renamed in seconds.
Requirements

Python 3.6 or newer
Built-in tkinter (comes with standard Python installation)

No extra packages to install!
Safety Notes

The script never overwrites existing files
It skips hidden files (starting with .)
It only renames files (not folders)
Always test on a small folder or backup first (though it's designed to be safe)

Contributing
Found a bug? Want a new feature (like dry-run preview, file type filter, undo)?
Feel free to open an issue or submit a pull request!
License
MIT License – free to use, modify, and share.

Made with ❤️ to save you from manual renaming hell.
⭐ If this helped you, give it a star – it means the world!
Let me know in the issues what you used it for! 🚀
