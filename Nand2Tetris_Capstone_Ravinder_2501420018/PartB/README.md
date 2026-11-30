# Part B — Two-Pass Hack Assembler

`assembler.py` performs:
1. First pass: strips comments/blank lines and records label ROM addresses.
2. Second pass: translates A- and C-instructions to 16-bit Hack machine code.
3. Symbol allocation: assigns variables from RAM address 16 onward.
4. K=18 feature: exports user-defined labels and variables to `symbols.txt`.

## Included examples
- `Add.asm` and generated `Add.hack`
- `TestFiles/AssemblerFeatureTest.asm`, generated `.hack` and `symbols.txt`
- `TestDuplicate.asm` to verify duplicate-label rejection
- `Tests/test_assembler.py` automated smoke tests

Run:
```bash
python assembler.py Add.asm
python assembler.py TestFiles/AssemblerFeatureTest.asm
python Tests/test_assembler.py
```
