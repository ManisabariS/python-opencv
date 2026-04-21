import os
import shutil

# File information
print(os.path.exists('file.txt'))
print(os.path.isfile('file.txt'))
print(os.path.isdir('directory'))
print(os.path.getsize('file.txt'))
print(os.path.getmtime('file.txt'))  # Modification time

# Directory operations
os.mkdir('directory')  # Create directory
os.makedirs('parent/child/grandchild')  # Create nested directories
os.rmdir('empty_directory')  # Remove empty directory
shutil.rmtree('directory')  # Remove directory with contents

# File operations
os.rename('old.txt', 'new.txt')  # Rename file
os.remove('file.txt')  # Delete file
shutil.copy('source.txt', 'destination.txt')  # Copy file
shutil.move('source.txt', 'destination/')  # Move file

# Listing directory contents
files = os.listdir('.')  # List all files and directories
print(files)

# Walking through directory tree
for root, dirs, files in os.walk('.'):
    for file in files:
        print(os.path.join(root, file))

# Path manipulation
path = os.path.join('folder', 'subfolder', 'file.txt')
print(path)
print(os.path.basename(path))  # file.txt
print(os.path.dirname(path))    # folder/subfolder
print(os.path.splitext(path))   # ('folder/subfolder/file', '.txt')