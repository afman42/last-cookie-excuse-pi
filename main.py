import os

ENTRY_TEXT = "In my defense, 'last cookie' sounded like 'last chance,' and I don't waste Christmas miracles."


def write_entry(out_dir=None):
    """Write ENTRY_TEXT to entry.txt in out_dir, defaulting to MAKEFUN_OUTPUT_DIR or /output."""
    out_dir = out_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    return path


if __name__ == "__main__":
    write_entry()
