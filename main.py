from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler 
import os
import json
import shutil
from dotenv import load_dotenv
from datetime import datetime
load_dotenv()

with open("file.json",'r',encoding='utf-8') as file:
    folders = json.load(file)

watch_folder = os.getenv("WATCH_FOLDER")
log_file = "moved.log"

class filehandler(FileSystemEventHandler):
    def on_created(self, event):
        if event.is_directory:
            return
        
        moved = False
        file_path = event.src_path
        ext = os.path.splitext(file_path)[1].lower()
        for folder , value in folders.items():
            if ext in value:
                dist = os.path.join(watch_folder,folder)
                os.makedirs(dist,exist_ok=True)
                shutil.move(file_path,dist)
                log_write(file_path,dist)
                moved =True
                break
            if not moved:
                others = os.path.join(watch_folder,"other_files")
                os.makedirs(others, exist_ok=True)
                shutil.move(file_path,others)
                log_write(file_path,others)

def log_write(src,dest):
    with open(log_file,'a') as f:
        f.write(f"{datetime.now()} \n source:{src} \n moved to:{dest}\n")

if __name__ == "__main__":
    fh =filehandler()
    observer = Observer()
    observer.schedule(fh,watch_folder,recursive=False)
    observer.start()

    try:
        while True:
            pass
    except KeyboardInterrupt:
        observer.stop()

    observer.join()
