#!/usr/bin/env python3

import sys

import numpy as np

from fasta import readFASTA


#====================#
# Read in parameters #
#====================#

fasta_file = sys.argv[1]
sigma_file = sys.argv[2]
gap_penalty = float(sys.argv[3])
out_file = sys.argv[4]

# The scoring matrix is assumed to be named "sigma_file" and the 
# output filename is assumed to be named "out_file" in later code


# Read the scoring matrix into a dictionary
fs = open(sigma_file)
sigma = {}
alphabet = fs.readline().strip().split()
for line in fs:
	line = line.rstrip().split()
	for i in range(1, len(line)):
		sigma[(alphabet[i - 1], line[0])] = float(line[i])
fs.close()

# Read in the actual sequences using readFASTA
with open(fasta_file) as f:
    input_sequences = readFASTA(f)

seq1_id, sequence1 = input_sequences[0]
seq2_id, sequence2 = input_sequences[1]



#=====================#
# Initialize F matrix #
#=====================#
n = len(sequence1)
m = len(sequence2)
F_matrix = np.zeros((n+1, m+1), int)

# fill the first column
for i in range(1, n + 1):
    F_matrix[i, 0] = F_matrix[i - 1, 0] + gap_penalty

# fill the first row
for i in range(1, m + 1):
	F_matrix[0, i] = F_matrix[0, i - 1] + gap_penalty

#=============================#
# Initialize Traceback Matrix #
#=============================#

traceback = np.full((n+1, m+1), "?", dtype = "U1")

traceback[0, 1:] = "L"
traceback[1:, 0] = "U"
traceback[0, 0] = "S"

#===================#
# Populate Matrices #
#===================#

for x in range(1, n + 1):
	for y in range(1, m + 1):
		up_score = F_matrix[x - 1, y] + gap_penalty
		left_score = F_matrix[x, y - 1] + gap_penalty
		diagonal_score = F_matrix[x - 1, y - 1] + sigma[(sequence1[x - 1], sequence2[y - 1])]
		best_score = max(up_score, left_score, diagonal_score)
		F_matrix[x,y] = best_score

		# trace back 
		if best_score == up_score:
			traceback[x, y] = "U"
		elif best_score == left_score:
			traceback[x, y] = "L"
		else:
			traceback[x, y] = "D"

#========================================#
# Follow traceback to generate alignment #
#========================================#

# The aligned sequences are assumed to be strings named sequence1_aligment
# and sequence2_alignment in later code

sequence1_alignment = []
sequence2_alignment = []

x = n
y = m

while x > 0 or y > 0:
	if traceback[x, y] == "D":
		sequence1_alignment.append(sequence1[x - 1])
		sequence2_alignment.append(sequence2[y - 1])
		x -= 1
		y -=1
	elif traceback[x, y] == "U":
		sequence1_alignment.append(sequence1[x - 1])
		sequence2_alignment.append("-")
		x -= 1
	else:
		sequence1_alignment.append("-")
		sequence2_alignment.append(sequence2[y - 1])
		y -=1

sequence1_alignment = "".join(sequence1_alignment[::-1])
sequence2_alignment = "".join(sequence2_alignment[::-1])


#=================================#
# Generate the identity alignment #
#=================================#

# This is just the bit between the two aligned sequences that
# denotes whether the two sequences have perfect identity
# at each position (a | symbol) or not.

identity_alignment = ''
for i in range(len(sequence1_alignment)):
	if sequence1_alignment[i] == sequence2_alignment[i]:
		identity_alignment += '|'
	else:
		identity_alignment += ' '


#===========================#
# Write alignment to output #
#===========================#

# Certainly not necessary, but this writes 100 positions at
# a time to the output, rather than all of it at once.

output = open(out_file, 'w')

for i in range(0, len(identity_alignment), 100):
	output.write(sequence1_alignment[i:i+100] + '\n')
	output.write(identity_alignment[i:i+100] + '\n')
	output.write(sequence2_alignment[i:i+100] + '\n\n\n')


#=============================#
# Calculate sequence identity #
#=============================#
# count gaps
gaps1 = sequence1_alignment.count("-")
gaps2 = sequence2_alignment.count("-")

# count matched
matches = identity_alignment.count("|")

# calculation
identity1 = matches / n * 100
identity2 = matches / m * 100

alignment_score = F_matrix[n, m]

#======================#
# Print alignment info #
#======================#

# You need the number of gaps in each sequence, the sequence identity in
# each sequence, and the total alignment score

print("Gaps in sequence 1:", gaps1)
print("Gaps in sequence 2:", gaps2)
print(f"Sequence 1 identity: {identity1:.2f}%")
print(f"Sequence 2 identity: {identity2:.2f}%")
print("Alignment score:", alignment_score)