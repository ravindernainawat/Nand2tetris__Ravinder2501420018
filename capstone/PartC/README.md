# Part C — Box Program

The program polls the keyboard. When a key is pressed, it fills a rectangle black; when no key is pressed, it clears the rectangle.

- Top-left: row 18, column 0
- Height: 20 rows
- Width: 48 pixels (3 screen words)
- First screen word: 16960
- `Box.hack` is the machine-code output.

Run `python PartC/assembler.py PartC/Box.asm` from the repository root. Verify the result in the official Hack CPU Emulator. A visual emulator screenshot is not included yet.
