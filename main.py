import os

MAX_CHARS = 200


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(text)}")
    return text

ENTRY = "Day 23 without water: I have started leaning toward the window, not for the light, but so the neighbors can witness what you did."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(validate(ENTRY))
