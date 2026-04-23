# Password Manager (Python)

This is one of my first Python projects — a simple password manager built with Tkinter.

## Features

* Generates strong random passwords
* Saves passwords locally using a JSON file
* Allows searching credentials by website
* Automatically copies generated passwords to clipboard

## Tech Stack

* Python
* Tkinter (GUI)
* JSON (data storage)
* Pyperclip

## How to Run

1. Install Python
2. Install the required package:

   ```
   pip install pyperclip
   ```
3. Run the application:

   ```
   python main.py
   ```

## Notes

* Passwords are stored locally in a JSON file
* This is an educational project — not intended for storing sensitive data

## Screenshots

![App Screenshot](img.png)
![App Screenshot](img_1.png)

After pressing the **Add** button, a confirmation window appears to verify the credentials.
The generated password is also automatically copied to the clipboard.

## What I Learned

* Building a GUI using Tkinter
* Working with JSON for data storage
* Handling errors in Python
* Structuring a small application

## Future Improvements

* Encrypt stored passwords instead of saving them as plain text
* Add a master password for accessing the application
* Improve the UI/UX design
* Add update and delete functionality for entries
* Implement a password strength indicator
* Replace JSON with SQLite for better data management
* Package the app as an executable (cross-platform support)
