import os

ENTRY = "Error 429: Too Many Requests — your social battery is rate-limited; please retry small talk after coffee and one silent commute."


def main():
    assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words, limit is 25"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)



if __name__ == "__main__":
    main()
