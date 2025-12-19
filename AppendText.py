import os
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

def main():
    # Create a hidden tkinter window (no ugly blank window)
    root = tk.Tk()
    root.withdraw()

    # 1. Ask user to choose a folder
    folder = filedialog.askdirectory(title="Select the folder with files to rename")
    if not folder:
        print("No folder selected. Goodbye!")
        return

    # 2. Ask what text to append
    text_to_add = simpledialog.askstring("Text to add",
                                        "What text do you want to add to the filenames?\n"
                                        "(example: _backup, photo2025, v2)",
                                        parent=root)
    if not text_to_add:
        print("No text entered. Goodbye!")
        return

    # 3. Ask front or end
    position = simpledialog.askstring("Position",
                                     "Add the text at the:\n1 = beginning (front)\n2 = end (before extension)\nType 1 or 2",
                                     parent=root)
    
    if position not in ["1", "2"]:
        messagebox.showerror("Error", "Please type 1 or 2 only. Script stopped.")
        return

    add_to_front = position == "1"

    # 4. Confirm with user
    if not messagebox.askyesno("Confirm",
                              f"Ready to rename files in:\n{folder}\n\n"
                              f"Add '{text_to_add}' to the {'beginning' if add_to_front else 'end (before extension)'}?\n\n"
                              "Click Yes to proceed. This cannot be undone!"):
        print("Cancelled by user. Nothing changed.")
        return

    # 5. Do the renaming
    renamed_count = 0
    skipped_count = 0

    for filename in os.listdir(folder):
        full_path = os.path.join(folder, filename)

        # Skip folders and hidden files
        if not os.path.isfile(full_path) or filename.startswith('.'):
            continue

        # Split into name and extension
        name, ext = os.path.splitext(filename)

        # Build new name
        if add_to_front:
            new_name = text_to_add + name + ext
        else:
            new_name = name + text_to_add + ext

        new_full_path = os.path.join(folder, new_name)

        # Skip if file would overwrite an existing file
        if os.path.exists(new_full_path):
            print(f"Skipped (would overwrite): {filename} → {new_name}")
            skipped_count += 1
            continue

        # Rename
        os.rename(full_path, new_full_path)
        print(f"Renamed: {filename} → {new_name}")
        renamed_count += 1

    # 6. Show result
    message = f"Done!\n\nRenamed {renamed_count} files.\nSkipped {skipped_count} files (would have overwritten).\n\nFolder: {folder}"
    messagebox.showinfo("Success", message)
    print(message)

if __name__ == "__main__":
    main()