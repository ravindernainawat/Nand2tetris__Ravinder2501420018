#!/usr/bin/env python3
"""Two-pass Hack assembler. K=18 requires exporting user symbols."""
import sys, os, re

PREDEFINED = {'SP':0,'LCL':1,'ARG':2,'THIS':3,'THAT':4,
              **{f'R{i}':i for i in range(16)}, 'SCREEN':16384,'KBD':24576}
COMP = {
'0':'0101010','1':'0111111','-1':'0111010','D':'0001100','A':'0110000','!D':'0001101','!A':'0110001','-D':'0001111','-A':'0110011',
'D+1':'0011111','A+1':'0110111','D-1':'0001110','A-1':'0110010','D+A':'0000010','D-A':'0010011','A-D':'0000111','D&A':'0000000','D|A':'0010101',
'M':'1110000','!M':'1110001','-M':'1110011','M+1':'1110111','M-1':'1110010','D+M':'1000010','D-M':'1010011','M-D':'1000111','D&M':'1000000','D|M':'1010101'}
COMP.update({'A+D':COMP['D+A'],'M+D':COMP['D+M'],'A&D':COMP['D&A'],'M&D':COMP['D&M'],'A|D':COMP['D|A'],'M|D':COMP['D|M']})
DEST={'':'000','M':'001','D':'010','MD':'011','A':'100','AM':'101','AD':'110','AMD':'111'}
JUMP={'':'000','JGT':'001','JEQ':'010','JGE':'011','JLT':'100','JNE':'101','JLE':'110','JMP':'111'}
VALID=re.compile(r'^[A-Za-z_.$:][A-Za-z0-9_.$:]*$')

def assemble(filename):
    with open(filename,encoding='utf-8') as f: raw=f.readlines()
    symbols=PREDEFINED.copy(); instructions=[]
    for no,line in enumerate(raw,1):
        line=line.split('//')[0].strip()
        if not line: continue
        if line.startswith('(') or line.endswith(')'):
            if not(line.startswith('(') and line.endswith(')')): raise ValueError(f"Line {no}: malformed label")
            label=line[1:-1].strip()
            if not VALID.fullmatch(label): raise ValueError(f"Line {no}: invalid label")
            if label in symbols: raise ValueError(f"Line {no}: duplicate/reserved label {label}")
            symbols[label]=len(instructions)
        else: instructions.append((line,no))
    output=[]; next_var=16
    for line,no in instructions:
        if line.startswith('@'):
            value=line[1:].strip()
            if not value: raise ValueError(f"Line {no}: missing A-instruction value")
            if value.isdigit(): address=int(value)
            else:
                if not VALID.fullmatch(value): raise ValueError(f"Line {no}: invalid symbol {value}")
                if value not in symbols: symbols[value]=next_var; next_var+=1
                address=symbols[value]
            if not 0<=address<=32767: raise ValueError(f"Line {no}: address out of range")
            output.append(f'{address:016b}')
        else:
            dest,rest='',line
            if '=' in rest:
                if rest.count('=')!=1: raise ValueError(f"Line {no}: malformed destination")
                dest,rest=rest.split('=',1)
            if ';' in rest:
                if rest.count(';')!=1: raise ValueError(f"Line {no}: malformed jump")
                comp,jump=rest.split(';',1)
            else: comp,jump=rest,''
            dest,comp,jump=dest.strip(),comp.strip(),jump.strip()
            if dest not in DEST: raise ValueError(f"Line {no}: invalid dest {dest}")
            if comp not in COMP: raise ValueError(f"Line {no}: invalid comp {comp}")
            if jump not in JUMP: raise ValueError(f"Line {no}: invalid jump {jump}")
            output.append('111'+COMP[comp]+DEST[dest]+JUMP[jump])
    out=os.path.splitext(filename)[0]+'.hack'
    with open(out,'w',encoding='utf-8') as f: f.write('\n'.join(output)+'\n')
    user=sorted(((k,v) for k,v in symbols.items() if k not in PREDEFINED),key=lambda x:(x[1],x[0]))
    sym=os.path.join(os.path.dirname(os.path.abspath(filename)),'symbols.txt')
    with open(sym,'w',encoding='utf-8') as f:
        f.write('# Roll No: 2501420018 | K=18 | K mod 3=0\n# User-defined labels and variables: SYMBOL = ADDRESS\n')
        for k,v in user: f.write(f'{k} = {v}\n')
    print(f'Assembled {filename} -> {out}; exported {len(user)} symbols -> {sym}')

if __name__=='__main__':
    if len(sys.argv)!=2: print('Usage: python assembler.py <file.asm>'); sys.exit(1)
    try: assemble(sys.argv[1])
    except (OSError,ValueError) as e: print(f'Assembler error: {e}',file=sys.stderr); sys.exit(1)
