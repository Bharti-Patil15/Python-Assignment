import os
import shutil



print("Working with paths and directories")
current_dir = os.getcwd()
print(f"Current Directory: {current_dir}")


new_dir = os.path.join(current_dir, "test_dir")
if not os.path.exists(new_dir):
    os.mkdir(new_dir)
    print(f"Directory created: {new_dir}")


file_name = os.path.join(new_dir, "sample.txt")
with open(file_name, "w") as file:
    file.write("This is a sample file.")

print("\nFile Information")
print(f"File Path: {file_name}")
print(f"File Exists: {os.path.exists(file_name)}")
print(f"File Size: {os.path.getsize(file_name)} bytes")
print(f"Last Modified: {os.path.getmtime(file_name)}")
print(f"Absolute Path: {os.path.abspath(file_name)}")


new_file_name = os.path.join(new_dir, "renamed_sample.txt")
os.rename(file_name, new_file_name)
print(f"\nFile Renamed to: {new_file_name}")


moved_file_path = os.path.join(current_dir, "renamed_sample.txt")
shutil.move(new_file_name, moved_file_path)
print(f"File Moved to: {moved_file_path}")


copied_file_path = os.path.join(current_dir, "copied_sample.txt")
shutil.copy(moved_file_path, copied_file_path)
print(f"File Copied to: {copied_file_path}")


os.remove(moved_file_path)
print(f"File Removed: {moved_file_path}")
os.remove(copied_file_path)
print(f"Copied File Removed: {copied_file_path}")


os.rmdir(new_dir)
print(f"Directory Removed: {new_dir}")

"""
OUTPUT
Working with paths and directories
Current Directory: D:\Power BI\Practicals
Directory created: D:\Power BI\Practicals\test_dir

File Information
File Path: D:\Power BI\Practicals\test_dir\sample.txt
File Exists: True
File Size: 22 bytes
Last Modified: 1797432765.4613752
Absolute Path: D:\Power BI\Practicals\test_dir\sample.txt

File Renamed to: D:\Power BI\Practicals\test_dir\renamed_sample.txt
File Moved to: D:\Power BI\Practicals\renamed_sample.txt
File Copied to: D:\Power BI\Practicals\copied_sample.txt
File Removed: D:\Power BI\Practicals\renamed_sample.txt
Copied File Removed: D:\Power BI\Practicals\copied_sample.txt
Directory Removed: D:\Power BI\Practicals\test_dir"""