# File & Folder Organizer Pro

A Python automation tool that monitors a folder in real-time and automatically moves files into categorized folders based on file type.  
Perfect for keeping your Downloads or Desktop clean and organized.

---

## 📌 Features
- **Real-time monitoring** using `watchdog`
- **Customizable categories** via `file.json`
- **Secure configuration** using `.env`
- **Automatic logging** of all file moves
- **Fallback "Others" folder** for uncategorized files

---

## 📂 Project Structure
```

FileOrganizer/
│-- file\_organizer.py     # Main script
│-- file.json             # File type configuration
│-- .env                  # Environment variables
│-- moved.log             # Log of moved files
│-- .gitignore            # Ignore unnecessary files in Git
│-- README.md             # Project documentation

````

---

## ⚙️ Setup & Installation

1. **Clone the repository**
```bash
git clone https://github.com/YourUsername/FileOrganizer.git
cd FileOrganizer
````

2. **Install dependencies**

```bash
pip install watchdog python-dotenv
```

3. **Set up `.env`**

```
WATCH_FOLDER="C:\\Users\\YourUsername\\Downloads"
```

4. **Create `file.json`**

```json
{
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Music": [".mp3", ".wav", ".flac"],
    "Videos": [".mp4", ".mkv", ".avi"]
}
```

5. **Run the script**

```bash
python file_organizer.py
```

---

## 🖥️ How It Works

1. Monitors the specified folder in `.env`.
2. When a file is created, checks its extension in `file.json`.
3. Moves it to the matching category folder.
4. Logs the move in `moved.log`.

---

## 📜 License

This project is open-source and free to use for personal and educational purposes.