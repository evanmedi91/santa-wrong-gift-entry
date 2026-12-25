# Santa's one-line excuse for the wrong gift.
import os
from pathlib import Path

TEXT = 'I labeled every box "miscellaneous", even I was surprised, and I packed them.'

def main():
    print(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
    else:
        out_path = Path(__file__).resolve().parent / "entry.txt"
    out_path.write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
