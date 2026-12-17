import os

# Delete Prod, Say Please — one short, polite, funny note.
ENTRY = "Terribly sorry — I deleted prod. Please forgive me; I thanked it warmly on its way out."


def main() -> None:
    assert "\n" not in ENTRY
    assert len(ENTRY) < 200, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == ENTRY + "\n", repr(read_back)
    assert len(read_back.strip().splitlines()) == 1
    print(ENTRY)
    print(f"chars={len(ENTRY)}")


if __name__ == "__main__":
    main()
