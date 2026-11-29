// Nand2Tetris-I Capstone — Make the Computer Draw a Box
// Student: Ravinder | Roll No: 2501420018 | K=18
// K mod 4 = 2 => width = 48 pixels (3 screen words)
// K mod 3 = 0 => export labels and variables to symbols.txt
// Top-left: screen row 18, column 0. Height: 20 rows.
// Keyboard pressed: black (-1); released: white (0).

(LOOP)
@KBD
D=M
@BLACK
D;JNE
@0
D=A
@FILL
M=D
@DRAW
0;JMP

(BLACK)
@1
D=-A
@FILL
M=D

(DRAW)
@16960
D=A
@PTR
M=D
@20
D=A
@ROWS
M=D

(ROW_LOOP)
@FILL
D=M
@PTR
A=M
M=D
@PTR
M=M+1
A=M
M=D
@PTR
M=M+1
A=M
M=D

// PTR is start+2. Add 30 to reach next row (32 words total).
@30
D=A
@PTR
M=D+M
@ROWS
M=M-1
D=M
@ROW_LOOP
D;JGT
@LOOP
0;JMP
