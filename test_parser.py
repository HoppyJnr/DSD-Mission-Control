from config import Config
from watchers.parser import EventTail

tail = EventTail(
    Config.DSD_FOLDER + r"\1R-DSDPlus.event"
)

print("Watching Event File...")

while True:

    lines = tail.read_new_lines()

    for line in lines:
        print(line)