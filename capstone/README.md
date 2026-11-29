# Nand2Tetris-I Capstone: Make the Computer Draw a Box

**Student:** Ravinder  
**Roll No.:** 2501420018  
**K:** 18

## Personalized requirements
- K mod 3 = 0: export user-defined labels and variables to `symbols.txt`.
- K mod 4 = 2: box width = 48 pixels (3 screen words).
- Position: row 18, column 0.
- Height: 20 rows.
- First screen word: 16960 (16384 + 18 × 32).

## Contents
- `PartA/`: CPU.hdl, Memory.hdl and Computer.hdl.
- `PartB/`: two-pass Python assembler, sample source and output, symbol table.
- `PartC/`: Box.asm, generated Box.hack and symbol table.
- `Evidence/`: genuine simulator screenshots supplied for CPU, Memory and ComputerAdd.

## Run
```bash
python PartB/assembler.py PartB/Add.asm
python PartC/assembler.py PartC/Box.asm
```

## Verification scope
The supplied Hardware Simulator screenshots show successful CPU.tst, Memory.tst and ComputerAdd runs. The local assembler checks cover the included examples, symbol export and duplicate-label handling. The Box program has not been visually verified in the CPU Emulator in the supplied evidence. ComputerMax, ComputerRect, and the Part B official comparison screenshots are not included as verified results.
