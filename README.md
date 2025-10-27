# kb-task-4

Bulk File Renamer (Python CLI Tool)
Project Overview
This project is a Python command-line script that automatically renames all files in a specified folder to a consistent sequential pattern (e.g., file_1.txt, file_2.txt, etc.). It’s a practical automation tool for quickly organizing files—ideal for learning about file handling, the os module, and scripting for real-world use.

Features
Scans a user-provided folder and renames all files using a base pattern with sequence numbering

Maintains file extensions for all renamed files

Uses os and os.path modules for robust and cross-platform file operations

Prompts user for folder path input

Handles potential errors (like invalid paths, lack of permissions, or empty folders)

Easy to modify for other naming patterns or bulk operations

How to Run
Have Python installed on your system.

Clone or download this script as rename_files.py.

Place your target files in a folder you wish to rename.

Open a terminal, go to the script directory, and run:

text
python rename_files.py
Enter the full path to your folder at the prompt (e.g., D:\Projects\Photos or /home/user/Docs).

All files in that folder will be renamed in the desired pattern (e.g., file_1.jpg, file_2.pdf).

Example Session
text
Enter folder path: D:\TestFiles
Files renamed successfully!
Before:
img1.jpg, notes.txt, report.pdf
After:
file_1.jpg, file_2.txt, file_3.pdf

What I Learned
Automating mundane file organization using Python scripting

Using os.listdir(), os.rename(), and path handling to interact with the filesystem

Building scripts that require user input and protect against errors (e.g., invalid paths or permissions)

Understanding edge cases, such as empty folders or files in use

Potential Improvements
Skip hidden files or allow filtering by file type

Customizable naming pattern and base name via command-line arguments

Add logging for audit/history of renamed files

Option to preview changes before applying
