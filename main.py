from pathlib import Path
import os

TEXT = '📴'

def main():
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
