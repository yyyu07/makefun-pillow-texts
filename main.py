# Creative angle: the pillow frames the beloved "cool side" flip as a
# relationship betrayal, timed for the third flip of the night.
TEXT = (
    "You flipped me to the cool side three times tonight; "
    "I am now just a lukewarm envelope with abandonment issues."
)

assert "\n" not in TEXT
assert "  " not in TEXT
assert len(TEXT) <= 140, len(TEXT)
assert TEXT.endswith(".")
assert not TEXT.endswith("..")

print(TEXT)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
except OSError:
    pass
