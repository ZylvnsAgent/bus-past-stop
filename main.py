"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

Prints the entry and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""
import os

ENTRY = "Sorry I'm late — the 8:10 drove right past my stop, I chased it four blocks, caught it at the lights, and got applause I'm now expected to earn daily."


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except Exception as exc:
        print("entry printed above; file write skipped:", exc)


if __name__ == "__main__":
    main()
