# The chip

64 cores in an 8 x 8 grid. Row 0 is the top, column 0 the left. Every core runs its own program, one instruction at a time, all on the same clock.

## A core
- 16 registers, r0 to r15, 32-bit signed, wrapping. r0 is always 0.
- 256 words of memory of its own, all 0 at the start. Addresses outside 0 to 255 are an error.
- At most 256 instructions.
- A queue from each neighbour, 4 words deep.

## Instructions
`b` is a register or a whole number. Labels are `name:` on a line of their own. `#` starts a comment.

| Instruction | Does | Cycles |
|---|---|---|
| `li d, n` / `mov d, a` | load a number / copy | 1 |
| `add` `sub` `and` `or` `xor` `shl` `shr` `min` `max` `d, a, b` | arithmetic (`shr` keeps the sign) | 1 |
| `mul d, a, b` | low 32 bits | 2 |
| `ld d, k(a)` | read memory at a + k | 2 |
| `st s, k(a)` | write s to memory at a + k | 1 |
| `beq` `bne` `blt` `bge` `a, b, label` | branch | 1, or 2 if taken |
| `jmp label` | jump | 2 |
| `in d, X` | take a word from the queue on side X (N E S W) | 1, waits while empty |
| `out X, a` | send a word to the neighbour on side X | 1, waits while that queue is full |
| `halt` | stop | |

A word sent in one cycle can be taken in the next. A slot freed in one cycle can be filled in the next.

## Getting data in and out
Input comes in on the west side of column 0, output leaves on the east side of column 7. Word i of the input arrives in row i mod 8, in order; word i of the output must leave from row i mod 8, in order. Input is always ready and output is never blocked. The other outside edges are dead: using them is an error.

A run ends when all the output has left. The cycle count is the time of the last word. If every core is stuck, the run fails.

## Kernels
All values are whole numbers. `chip/kernels.py` has the exact definitions, inputs and targets.

| Kernel | Input | Output |
|---|---|---|
| copy | 1024 words | the same (a working example is there) |
| prefix | 1024 words | running sum |
| transpose | 64 x 64, by rows | 64 x 64, transposed |
| hist | 2048 values from 0 to 63 | 64 counts |
| fir | 1024 words, then 16 weights | sum of w[j] * x[i-j], x before the start is 0 |
| matmul | two 24 x 24 matrices, by rows | the product, by rows |
| sort | 1024 words | sorted, smallest first |
| edit | two strings of 128 symbols | one word: their edit distance |
