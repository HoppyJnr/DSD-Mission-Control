from watchers.parser import EventParser

parser = EventParser()

sample = "2026/07/01 08:07:33 Freq=422.475000 NAC=2D4 Group call; TG=12064 [ Hunter/Lower Mid North Coast Police (TDMA)] Src=EXTERNAL Ch=422.225-2 Pri0 3s"

result = parser.parse(sample)

for key, value in result.items():
    print(f"{key:15} : {value}")