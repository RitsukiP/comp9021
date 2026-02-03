# Written by *** for COMP9021


# Write a program that reads a non-negative integer interpreted as an
# encoding of a finite set of integers (positive, negative, and zero),
# and outputs both the decoded set and the corresponding running-sum set.
# Each set is encoded as an integer whose binary representation specifies
# which integers belong to it, according to the following rule:
# - Even bit positions (0, 2, 4, …) correspond to non-negative integers
# 0, 1, 2, …
# - Odd bit positions (1, 3, 5, …) correspond to negative integers
# –1, –2, –3, …
# Thus, for example, bit 0 encodes 0, bit 1 encodes –1, bit 2 encodes 1,
# bit 3 encodes –2, and so on.
#
# Step 1: Prompt the user repeatedly until a valid non-negative integer
#         is entered. If the input is invalid (non-integer or negative),
#         display a message and ask again.
# Step 2: Decode the integer into the set it represents.
#         Display the decoded set in standard mathematical notation,
#         with elements sorted numerically, e.g. {–2, 0, 3}.
# Step 3: Compute the running-sum set from the decoded set:
#         - Sort the decoded set from smallest to largest,
#         - Traverse the sorted elements in order,
#         - After each element, add it to a running sum;
#           if the new sum from any of the previous ones,
#           include it in the running-sum set.
# Step 4: Encode the running-sum set as an integer using the same
#         bit-position rule.
# Step 5: Display the results compactly:
#         - One line for the original decoded set
#         - One line for the running-sum set and its encoding integer
#
# Example: Input:
#          Input a non-negative integer: 41
#            Since 41 in binary is 101001,
#            bits 0, 3, and 5 are set, corresponding to elements 0, -2, –3,
#            resulting in the set, displaying elements from smallest to
#            largest, {-3, -2, 0}.
#            Running sums: -3, -5, -5
#            Encoding integer of running-sum set: 544
#          Program output:
#          Original set (decoded from 41): {-3, -2, 0}
#          Running-sum set (encoded as 544): {-5, -3}
#
# Hint: You may find the Python module itertools useful.
#       Try using help(itertools) to discover the functions it provides.
#
# Note:
# - If the input integer is 0, no bits are set,
#   so it represents the empty set, here displayed as {}.
# - The running-sum set provides a compact representation of cumulative sums
#   of the elements in the original set.
# - The printed sets are sorted for clarity and ease of interpretation.

import itertools
from typing import Any, SupportsFloat, SupportsInt, SupportsIndex, SupportsComplex

# INSERT YOUR CODE HERE

# get input and keep prompting if invalid input
n = input("Input a non-negative integer: ")
copy_n, wrong_type = n, False
try:
    copy_n = int(copy_n)
except ValueError:
    wrong_type = True
while wrong_type or '.' in n or int(n) < 0:
    n = input("Incorrect input, please enter a non-negative integer: ")
    wrong_type = False

n_binary = bin(int(n))[2:]       # string of bin num
bin_length = len(n_binary)
bit_map = [bin_length - i - 1 for i in range(bin_length) \
           if n_binary[i] == '1']

"""Rule of encode
0, 2, 4, 6, ... -> 0, 1, 2, 3
1, 3, 5, 7, ... -> -1, -2, -3, -4
"""
def encoder(map_list):
    result = []
    for bit in map_list:
        decode_num = 0
        step_count = (bit // 2) + 1
        if bit % 2 == 0:  # even
            t = itertools.count(0, 1)
        else:  # odd
            t = itertools.count(-1, -1)
        for _ in range(step_count):
            decode_num = next(t)
        result.append(decode_num)
    result.sort(reverse=True)
    return result

"""Rule of decode
0, 1, 2, 3, ... -> 0, 2, 4, 6
-1, -2, -3, -4, ... -> 1, 3, 5, 7
"""
def decoder(code_list):
    result, encode_num = [], 0
    for x in code_list:
        if x >= 0:      # decode into even
            step_count = x
            t = itertools.count(0, 2)
        else:           # decode into odd
            step_count = abs(x + 1)
            t = itertools.count(1, 2)
        for _ in range(step_count + 1):
            encode_num = next(t)
        result.append(encode_num)
    return result


decoded_set = encoder(bit_map)
original_list = sorted(decoded_set)
print(f"Original set (decoded from {n}): {{{', '.join(map(str, sorted(set(original_list))))}}}")
run_sum, tp_sum = [], 0
for x in original_list:
    tp_sum += x
    run_sum.append(tp_sum)

encode_set = encoder(run_sum)
run_sum_set = sorted(encode_set)

decode_bitmap = decoder(bit_map)
decode_bitmap = [x for x in decode_bitmap if x > 0]
length = max(decode_bitmap)
decode_binary = [0] * length
for i in range(length):
    if length - i in decode_bitmap:
        decode_binary[i] = 1
bin_str = ''.join(map(str, decode_binary))
deci_num = int(bin_str, 2)
print(f"Running-sum set (encoded as {deci_num}): {{{', '.join(map(str, sorted(set(run_sum))))}}}")
