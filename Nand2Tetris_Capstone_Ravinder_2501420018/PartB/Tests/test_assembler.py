import pathlib, subprocess, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
ASM=ROOT/"assembler.py"
def run(src): return subprocess.run([sys.executable,str(ASM),str(src)],capture_output=True,text=True)
r=run(ROOT/"Add.asm"); assert r.returncode==0,r.stderr
words=(ROOT/"Add.hack").read_text().splitlines()
assert len(words)==6 and all(len(w)==16 and set(w)<={"0","1"} for w in words)
r=run(ROOT/"TestFiles"/"AssemblerFeatureTest.asm"); assert r.returncode==0,r.stderr
sym=(ROOT/"TestFiles"/"symbols.txt").read_text()
assert "START = " in sym and "END = " in sym and "counter = " in sym,sym
r=run(ROOT/"TestDuplicate.asm"); assert r.returncode!=0,"Duplicate label accepted"
assert "duplicate" in r.stderr.lower(),r.stderr
print("PASS: Add.asm -> 6 valid 16-bit instructions")
print("PASS: labels and variables exported to symbols.txt")
print("PASS: duplicate-label source rejected")
