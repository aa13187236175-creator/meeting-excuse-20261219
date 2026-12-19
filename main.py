import os

TEXT = "Sorry boss, my calendar app held a tiny mutiny and hid the meeting until it was already history."

def main():
    assert len(TEXT) <= 150, len(TEXT)
    assert 0 < len(TEXT.split()) <= 20, len(TEXT.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
