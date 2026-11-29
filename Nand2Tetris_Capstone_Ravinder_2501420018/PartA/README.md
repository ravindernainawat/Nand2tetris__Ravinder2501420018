# Part A — Hack Computer HDL

- `CPU.hdl`: A/C instruction execution, ALU, destination writes and jump control.
- `Memory.hdl`: RAM16K, Screen and Keyboard memory map.
- `Computer.hdl`: CPU + Memory + ROM32K integration.
- `Dependencies/`: HDL chips required by this implementation.

Run the official Nand2Tetris Hardware Simulator with the course-provided CPU, Memory and Computer test scripts. Keep dependencies available to the simulator.

**Verification status:** source-level checks only. No official Hardware Simulator run has been performed in this environment. Genuine screenshots belong in `../Evidence/PartA/` after simulator execution.

Run the source-level checks with `python Tests/check_hdl_sources.py`. These checks do not replace the official Hardware Simulator tests.
