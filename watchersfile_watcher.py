import time
from pathlib import Path

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from config import Config


class DSDFileHandler(FileSystemEventHandler):

    def on_modified(self, event):

        if event.is_directory:
            return

        filename = Path(event.src_path).name

        if filename == "1R-DSDPlus.event":
            print(f"[EVENT] {filename} updated")


def start_watcher():

    observer = Observer()

    observer.schedule(
        DSDFileHandler(),
        Config.DSD_FOLDER,
        recursive=False
    )

    observer.start()

    print("Watching:", Config.DSD_FOLDER)

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()

    observer.join()


if __name__ == "__main__":
    start_watcher()