# midnight-red-build
from pathlib import Path

midnight_excuse = "My commit message said 'trust me,' so the build turned red just to fact-check me at midnight."
excuse_length = len(midnight_excuse)


def deliver_excuse():
    entry_path = Path("/output/entry.txt")
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    # leave the mounted output folder untouched; only the file inside gets written
    entry_path.write_text(midnight_excuse, encoding="utf-8")
    entry_path.chmod(0o644)
    return excuse_length

# Midnight Red Build entry, ready to go.
deliver_excuse()
