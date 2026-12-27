# Jackputer

Jackputer is [[people/jack-luo|Jack Luo]]’s implementation of a computer design course in which larger circuits are assembled from NAND gates. [^jackputer] <!-- intro -->
Its browser viewer lets a reader reverse that process and inspect the smaller components inside a chip. [^jackputer] <!-- view -->

## Following a signal

Opening the arithmetic logic unit reveals blocks that select between signals, invert bits and combine inputs across a 16-bit word. [^jackputer] <!-- alu -->
A high-level drawing shows how those blocks fit together, while an expanded view exposes another layer of the design. [^jackputer] <!-- levels -->
The project compiles hardware description language files into structural Verilog to produce the diagrams. [^jackputer] <!-- build -->

## What the diagrams show

The documented examples include arithmetic circuits, memory chips and a program counter. [^jackputer] <!-- parts -->
As a [[concepts/project-learning|teaching example]], a chip can be read at the level of its function before the reader works down to the gates that implement it. [^jackputer][^journey] <!-- learning -->
