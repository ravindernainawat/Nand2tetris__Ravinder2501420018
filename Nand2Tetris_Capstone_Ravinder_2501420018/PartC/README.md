# Part C — Personalized Box Program

`Box.asm` draws a rectangle at screen row 18, column 0. It is 20 rows tall and 48 pixels wide (three 16-bit screen words per row).

- Keyboard key pressed: fill value `-1` (black).
- No key pressed: fill value `0` (white).
- First screen word: `16384 + 18 × 32 = 16960`.
- Three words are written per row; the pointer advances 32 words to the next row.
- `Box.hack` contains the assembled machine code.
- `symbols.txt` lists the four labels and three variables.

Run:
```bash
python assembler.py Box.asm
python Tests/test_box_output.py
```

The included test validates generated machine-code formatting and symbol export. It is not a substitute for running the program in the official CPU Emulator.
