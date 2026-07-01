import os
from config import Config

print("DSD+ Folder:")
print(Config.DSD_FOLDER)
print()

if os.path.exists(Config.DSD_FOLDER):
    print("✅ Folder found\n")

    files = sorted(os.listdir(Config.DSD_FOLDER))

    print("Files:")
    for f in files:
        print(" -", f)

else:
    print("❌ Folder not found")