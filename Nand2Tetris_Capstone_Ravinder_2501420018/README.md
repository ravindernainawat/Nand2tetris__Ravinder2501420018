# Nand2Tetris-I Capstone: Make the Computer Draw a Box

**Student:** Ravinder  
**Roll No.:** 2501420018  
**K:** 18

## Project contents
- `PartA/` — CPU, Memory and Computer HDL, supporting chips and a static source check.
- `PartB/` — two-pass Python Hack assembler, sample programs, generated `.hack` files, symbol export and tests.
- `PartC/` — personalized box-drawing assembly program, generated machine code, symbol table and checks.
- `Report/` — final report PDF.
- `Evidence/PartA/` — genuine screenshots from the student's online Hardware Simulator runs.

## Student-specific parameters
| Parameter | Value |
|---|---:|
| K | 18 |
| K mod 3 | 0, export user labels and variables to `symbols.txt` |
| K mod 4 | 2 |
| Top-left screen position | Row 18, column 0 |
| Height | 20 rows |
| Width | 48 pixels (3 screen words) |
| First screen word address | 16960 |

The Hack screen starts at address 16384 and contains 32 words per row. Thus the first word is `16384 + (18 × 32) = 16960`.

## Run local checks
From this folder:
```bash
python PartB/Tests/test_assembler.py
python PartC/Tests/test_box_output.py
python PartA/Tests/check_hdl_sources.py
```

## Assemble the programs
```bash
cd PartB
python assembler.py Add.asm
python assembler.py TestFiles/AssemblerFeatureTest.asm
cd ../PartC
python assembler.py Box.asm
```
The assembler writes a `.hack` file beside each `.asm` file and exports user-defined labels and variables to `symbols.txt`.

## Part A simulator evidence
The supplied genuine screenshots show successful comparison results for `CPU.tst`, `Memory.tst`, and `ComputerAdd`. They are stored in `Evidence/PartA/`.

## Part C execution
Load `PartC/Box.hack` in the Hack CPU Emulator. The program polls the keyboard and draws a filled rectangle when a key is pressed, clearing it when no key is pressed. The expected rectangle covers rows 18–37 and columns 0–47. **A separate CPU Emulator visual execution screenshot has not been supplied, so visual execution is not claimed as verified.**

## Verification scope
- Part A: official online Hardware Simulator comparison success is evidenced by the three included screenshots.
- Part B: automated Python tests cover the sample program, 16-bit output, symbol export and duplicate-label rejection.
- Part C: automated checks confirm generated 16-bit machine-code formatting and symbol export; CPU Emulator visual execution remains to be captured if required by the instructor.
