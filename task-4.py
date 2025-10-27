import os

def rename_files(folder_path):
    files = os.listdir(folder_path)
    for count, filename in enumerate(files, start=1):
        ext = filename.split('.')[-1]
        new_name = f"file_{count}.{ext}"
        src = os.path.join(folder_path, filename)
        dst = os.path.join(folder_path, new_name)
        os.rename(src, dst)
    print("Files renamed successfully!")

folder = input("Enter folder path: ")
rename_files(folder)
