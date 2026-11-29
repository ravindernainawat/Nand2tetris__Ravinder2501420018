from pathlib import Path

root = Path(__file__).resolve().parents[1]
required = ["CPU.hdl", "Memory.hdl", "Computer.hdl"]
for name in required:
    path = root / name
    assert path.exists(), f"Missing {name}"
    text = path.read_text(encoding="utf-8")
    assert "CHIP " in text and "PARTS:" in text, f"Invalid HDL source: {name}"
print("HDL source presence checks passed. Run official simulator tests separately.")
