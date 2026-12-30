"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

Prints the entry and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = "Sorry I'm late — the 8:10 drove right past my stop, I chased it four blocks, caught it at the lights, and got applause I'm now expected to earn daily."


def main():
    entry = ENTRY.strip()
    # One sentence, 150 chars: canonical excuse + 8:10 + four-block chase.
    if not entry or len(entry) > 200 or entry.count(".") != 1:
        print("warning: entry shape unexpected:", len(entry))
    print(entry)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(entry + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except Exception as exc:
        print("entry printed above; file write skipped:", exc)


if __name__ == "__main__":
    main()
