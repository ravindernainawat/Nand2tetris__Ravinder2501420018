from pathlib import Path

root = Path(__file__).resolve().parents[1]
words = (root / "Box.hack").read_text(encoding="utf-8").splitlines()
assert words and all(len(word) == 16 and set(word) <= {"0", "1"} for word in words)
symbols = (root / "symbols.txt").read_text(encoding="utf-8")
for name in ("LOOP", "BLACK", "DRAW", "FILL", "PTR", "ROWS", "ROW_LOOP"):
    assert name in symbols
print("Box machine-code format and symbol export checks passed. Run CPU Emulator for visual verification.")
