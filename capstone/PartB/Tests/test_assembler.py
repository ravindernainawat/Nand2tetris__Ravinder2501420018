import tempfile
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assembler import assemble

source = """(START)
@counter
M=1
@START
0;JMP
"""
with tempfile.TemporaryDirectory() as tmp:
    asm = Path(tmp) / "sample.asm"
    asm.write_text(source, encoding="utf-8")
    assemble(str(asm))
    words = (Path(tmp) / "sample.hack").read_text().splitlines()
    symbols = (Path(tmp) / "symbols.txt").read_text()
    assert len(words) == 4 and all(len(w) == 16 and set(w) <= {"0", "1"} for w in words)
    assert "START = 0" in symbols and "counter = 16" in symbols
print("Assembler smoke test passed.")
