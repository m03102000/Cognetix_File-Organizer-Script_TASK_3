import os
import shutil

def organize_files(folder_path):
    if not os.path.exists(folder_path):
        print("❌ Folder does not exist.")
        return

    files = os.listdir(folder_path)

    if not files:
        print("ℹ️ No files to organize in the selected folder.")
        return

    for file in files:
        full_path = os.path.join(folder_path, file)

        # Skip folders
        if os.path.isdir(full_path):
            continue

        # Get file extension
        _, extension = os.path.splitext(file)
        extension = extension.replace(".", "").lower()

        if extension == "":
            extension = "no_extension"

        # Create the subfolder
        new_folder = os.path.join(folder_path, extension)

        if not os.path.exists(new_folder):
            os.makedirs(new_folder)

        # Move file
        shutil.move(full_path, os.path.join(new_folder, file))

    print("✅ Files organized successfully!")


def main():
    print("===== FILE ORGANIZER =====")
    folder = input("Enter the folder path to organize: ")

    folder = folder.strip('"')  # Remove quotes if pasted

    organize_files(folder)


if __name__ == "__main__":
    main()
