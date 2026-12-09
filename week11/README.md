# Genome Assembly Assignment

### 1c. Why do we break reads into k-mers instead of just trying to find overlaps between the full-length reads directly?

Directly finding overlaps between full-length reads through pairwise comparisons is computationally expensive because the number of comparisons grows quadratically with the number of reads. By breaking reads into k-mers, we can effciently construct a De Bruijn graph using shared (k-1)-mer prefixes and suffixes without comparing every pair of reads. This makes genome assmebly more scalable for large sequencing datasets.

### 2c. Look at your printed graph. How many nodes have exactly one outgoing edge and one incoming edge? What does that tell you about the structure of this particular dataset (i.e., is there a unique, unambiguous path through it)? Why do the edges not all have the same weight?

- There are 11 nodes with exactly one incoming edge and one outgoing edge.

- The graph has no branching, so there is a unique and unambiguous path from the start node to the end node. 

- The edge weights differ because sequencing coverage varies across the genome, causing some k-mers to appear in more reads than others.

### 3b. Run your function and print the reconstructed sequence. Does it match a sequence you could have guessed by eye from the original reads?

The reconstructed sequence is `ATGGCGTGCACGTATG` (16 bp). It matches the sequence obtained by manually aligning and overlapping the original reads.

### 4b. Find a valid sequence that could be represented by this graph. Is it the only one? Why or why not?

One possible assembled sequence is CAATTCGGATCTTTCGGAATTGG. This seqeunce is not unique because the graph contains branching nodes and cycles caused by repetitive sequences. Different walks through the graph can produce difference sequences that are consistent with the observed k-mers.

### 4c. If you were an assembler developer, name one way you could reduce this ambiguity (e.g., something about read length, k-mer size, or paired-end information — one sentence of informed speculation is fine).

I think one way to reduce assembly ambiguity is to use longer sequencing reads. Reads that span an entire repetitive region and its unique flanking sequence can help distinguish repeat copies and resolve ambiguous paths in the De Bruijn graph.