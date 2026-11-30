from pathlib import Path
here=Path(__file__).resolve().parents[1]
words=(here/"Box.hack").read_text().splitlines()
assert len(words)==46
assert all(len(w)==16 and set(w)<={"0","1"} for w in words)
symbols=(here/"symbols.txt").read_text()
for name in ("LOOP","BLACK","DRAW","ROW_LOOP","FILL","PTR","ROWS"):
    assert name+" = " in symbols
print("PASS: Box.hack contains 46 valid 16-bit instructions")
print("PASS: all user labels and variables exported")
