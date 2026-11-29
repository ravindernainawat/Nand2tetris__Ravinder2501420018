# Part B — Two-Pass Hack Assembler
The Python assembler uses two passes. The first pass removes comments and blank lines and records labels. The second pass translates A- and C-instructions into 16-bit binary. Variables start at RAM address 16. Since K=18 and K mod 3=0, user-defined labels and variables are exported to symbols.txt.

Run from repository root:
```bash
python capstone/PartB/assembler.py capstone/PartB/Add.asm
python capstone/PartB/assembler.py capstone/PartB/TestFiles/AssemblerFeatureTest.asm
python capstone/PartB/Tests/test_assembler.py
```
