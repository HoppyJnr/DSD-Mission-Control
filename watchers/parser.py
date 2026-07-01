import os
import re
from pathlib import Path


class EventTail:

    def __init__(self, filename):

        self.filename = Path(filename)

        if self.filename.exists():
            self.position = self.filename.stat().st_size
        else:
            self.position = 0

    def read_new_lines(self):

        if not self.filename.exists():
            return []

        current_size = self.filename.stat().st_size

        # DSD+ restarted or truncated the file
        if current_size < self.position:
            self.position = 0

        with self.filename.open("r", encoding="utf-8", errors="ignore") as f:

            f.seek(self.position)

            lines = f.readlines()

            # Only advance if we actually received lines
            if lines:
                self.position = f.tell()

        return [line.rstrip("\r\n") for line in lines if line.strip()]


class EventParser:

    def parse(self, line):

        data = {
            "raw_line": line,
            "timestamp": None,
            "frequency": None,
            "nac": None,
            "event_type": None,
            "talkgroup": None,
            "talkgroup_name": None,
            "radio_id": None,
            "channel": None,
            "encrypted": False,
            "duration": None,
        }

        ts = re.search(r"^(\d{4}/\d{2}/\d{2}\s+\d{2}:\d{2}:\d{2})", line)
        if ts:
            data["timestamp"] = ts.group(1)

        freq = re.search(r"Freq=([\d\.]+)", line)
        if freq:
            data["frequency"] = freq.group(1)

        nac = re.search(r"NAC=([A-F0-9]+)", line)
        if nac:
            data["nac"] = nac.group(1)

        tg = re.search(r"TG=(\d+)", line)
        if tg:
            data["talkgroup"] = int(tg.group(1))

        alias = re.search(r"\[(.*?)\]", line)
        if alias:
            data["talkgroup_name"] = alias.group(1).strip()

        rid = re.search(r"RID=(\d+)", line)
        if rid:
            data["radio_id"] = rid.group(1)

        if data["radio_id"] is None:
            src = re.search(r"Src=([A-Z0-9]+)", line)
            if src:
                data["radio_id"] = src.group(1)

        ch = re.search(r"Ch=([^\s]+)", line)
        if ch:
            data["channel"] = ch.group(1)

        dur = re.search(r"(\d+)s$", line)
        if dur:
            data["duration"] = int(dur.group(1))

        if "Enc Group call" in line:
            data["event_type"] = "Encrypted Group Call"
            data["encrypted"] = True

        elif "Group call" in line:
            data["event_type"] = "Group Call"

        elif "Registration" in line:
            data["event_type"] = "Registration"

        elif "LRRP" in line:
            data["event_type"] = "LRRP"

        else:
            data["event_type"] = "Unknown"

        return data