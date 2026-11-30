import os
import shutil

print("JPG File Organizer")

old_folder = input("Enter source folder: ")
new_folder = input("Enter destination folder: ")

total = 0

if os.path.exists(old_folder):

    os.makedirs(new_folder, exist_ok=True)

    for name in os.listdir(old_folder):

        if name.lower().endswith(".jpg"):

            old_path = os.path.join(old_folder, name)
            new_path = os.path.join(new_folder, name)

            shutil.move(old_path, new_path)

            print(name, "moved successfully")
            total += 1

    print("\nTask completed!")
    print("Total files moved:", total)

else:
    print("Source folder not found!")

print("Program ended.")