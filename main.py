"""Funniest Cat Voicemail Greeting — one-line entry.

Writes the cat's voicemail greeting to the grader's output file.
The line is one greeting (120 characters at most), spoken in the cat's
own voice, with the punchline in its final words.
Candidate C3 (Biscuit, 110 characters) — chosen by Ahmad.
"""
import os

LINE = "Hey, it's Biscuit. I'm asleep in your clean laundry. If this is about the 4 a.m. screaming, I was hungry. Bye."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
