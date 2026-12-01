import pathlib, os

LINE = "My dog has one complaint about me: I leave for work, which he forgives the second I return, because he has the memory of a goldfish and the patience of one too."

def main():
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"entry.txt written: {len(LINE)} chars")

if __name__ == "__main__":
    main()
