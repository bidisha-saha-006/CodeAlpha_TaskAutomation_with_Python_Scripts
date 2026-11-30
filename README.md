📸 JPG File Organizer

🌟 About the Project

JPG File Organizer is a simple Python program that automatically moves JPG images from one folder to another.

This project was created to make file management easier and to practice basic Python programming concepts.

Instead of moving images manually, the program does the work automatically with just a few inputs.

✨ Features

- 📂 Takes source and destination folder paths from the user
- 🖼️ Finds JPG image files automatically
- 🚚 Moves images to the selected folder
- 📁 Creates the destination folder if it doesn't exist
- 🔢 Displays the total number of files moved
- ⚠️ Shows a message if the source folder is not found

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
"os"| Working with files and folders
"shutil"| Moving files

📁 Project Structure

JPG_File_Organizer/
│
├── jpg_automation.py
├── README.md
│
├── Images/
│   ├── photo1.jpg
│   └── photo2.jpg
│
└── My_Photos/

🚀 How to Run

1. Install Python

Download Python from the official website:

https://www.python.org/downloads/

2. Download the Project

Clone the repository or download the project files.

3. Open the Project

Open the project folder in VS Code.

4. Run the Program

Open the terminal and execute:

python jpg_automation.py

5. Enter Folder Paths

Enter source folder: Images
Enter destination folder: My_Photos

The program will automatically move the JPG images to the destination folder.

💻 Sample Output

JPG File Organizer
Enter source folder: Images
Enter destination folder: My_Photos

photo1.jpg moved successfully
photo2.jpg moved successfully

Task completed!
Total files moved: 2
Program ended.

📚 What I Learned

While creating this project, I practiced:

- File and folder handling in Python
- Using the "os" module
- Using the "shutil" module
- Working with loops and conditions
- Basic Python automation

⚠️ Note

The program moves JPG files from the source folder, so the original files will no longer remain there.

It is recommended to test the program with sample images first.

---