# midnight-red-build
from pathlib import Path

TEXT = "My commit message said 'trust me,' so the build turned red just to fact-check me at midnight."
SIZE = len(TEXT)


def save_line():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # the output folder is a mount point, leave it alone
    out.write_text(TEXT, encoding="utf-8")
    out.chmod(0o644)
    return SIZE

# Midnight Red Build entry.
save_line()
