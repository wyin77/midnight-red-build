# midnight-red-build
import os

LINE = "My commit message said 'trust me,' so the build turned red just to fact-check me at midnight."
ENTRY_CHARS = len(LINE)


def write_entry():
    os.makedirs("/output", exist_ok=True)
    # /output is a mount point: do not chmod it, only files inside it
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    return ENTRY_CHARS

# Submitted for Midnight Red Build.
# Run the entry writer
write_entry()
