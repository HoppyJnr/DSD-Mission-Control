import sys
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from config import Config
from watchers.parser import EventTail, EventParser
from services.event_queue import event_queue

EVENT_FILE = Path(Config.DSD_FOLDER) / "1R-DSDPlus.event"

tail = EventTail(str(EVENT_FILE))
parser = EventParser()


def start_watcher():

    print(f"Watching: {EVENT_FILE}")

    last_size = 0

    if EVENT_FILE.exists():
        last_size = EVENT_FILE.stat().st_size

    while True:

        try:

            if not EVENT_FILE.exists():
                time.sleep(0.25)
                continue

            current_size = EVENT_FILE.stat().st_size

            # File has been recreated or truncated
            if current_size < last_size:
                print("Event file restarted.")
                tail.position = 0
                last_size = current_size

            # New data has arrived
            elif current_size > last_size:

                print(
                    f"File grew: +{current_size-last_size} bytes"
                )

                last_size = current_size

                lines = tail.read_new_lines()

                print(f"Read {len(lines)} new lines")

                for line in lines:

                    data = parser.parse(line)

                    if data["event_type"] == "Unknown":
                        continue

                    print(
                        f"Queued: {data['event_type']}  "
                        f"TG={data['talkgroup']}  "
                        f"RID={data['radio_id']}"
                    )

                    event_queue.put(data)

            time.sleep(0.25)

        except Exception as e:

            print("Watcher Error:", e)
            time.sleep(1)


if __name__ == "__main__":
    start_watcher()