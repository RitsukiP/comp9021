# Written by *** for COMP9021


# Write a function monotone_lists(L) that
# splits the list L into consecutive sublists,
# each strictly monotonic (either strictly increasing
# or strictly decreasing).
#
# Assume that L is non-empty,
# all elements in L are strictly positive integers, and
# no two consecutive elements in L are equal.
#
# The function treats the input as if it were
# extended by a boundary value (0) at both the start
# and end, to help detect changes in monotonicity.
#
# It processes elements from left to right,
# grouping them into monotone sublists.
#
# When the monotone trend breaks, a new sublist begins.
#
# The output is a list of these monotone sublists,
# including the boundary values.
#
# Example 1: For L = [1, 2, 3, 2, 1, 2], the function returns
# [[0, 1, 2, 3], [3, 2, 1], [1, 2], [2, 0]].
#
# Example 2: For L = [1, 3, 2, 5, 4], the function returns
# [[0, 1, 3], [3, 2], [2, 5], [5, 4, 0]].
#
# Hint: The function uses comparisons among recent elements
# to decide whether to continue the current sublist or start a new one.

def monotone_lists(L):
    result = []
    if not L:
        return result

    cur_list = [0, L[0]]
    if len(L) == 1:
        result.append([0, L[0], 0])
        return result
    
    prev_increase = (L[0] < L[1])

    for i in range(1, len(L)):
        prev_e = L[i-1]
        cur_e = L[i]
        is_increase = (prev_e < cur_e)
        if is_increase == prev_increase:
            cur_list.append(cur_e)
        else:
            result.append(cur_list)
            cur_list = [prev_e, cur_e]
            prev_increase = is_increase
    if prev_increase:
        result.append(cur_list)
        cur_list = [cur_e, 0]
    else:
        cur_list.append(0)
    result.append(cur_list)

    return result
    # REPLACE THE RETURN STATEMENT ABOVE WITH YOUR CODE

# ------------------------------------------------------------


# Write a function cycles(L) that
# takes a list L representing a permutation of
# the set {0, 1, ..., n - 1} for some n ≥ 0
# (when n is equal to 0, the set is empty).
#
# For each index i in L, the function finds a sequence
# of elements by repeatedly applying the mapping defined
# by L, starting at i, until the sequence returns to i.
#
# The function returns a dictionary where each key is an
# index i, and the value is the list of elements encountered
# in this cycle.
#
# Example 1: For L = [2, 0, 1], the function returns
# {0: [2, 1, 0], 1: [0, 2, 1], 2: [1, 0, 2]}.
#
# Example 2: For L = [2, 0, 1, 3, 5, 4], the function returns
# {
#     0: [2, 1, 0],
#     1: [0, 2, 1],
#     2: [1, 0, 2],
#     3: [3],
#     4: [4, 5],
#     5: [5, 4]
# }
#
# Hint: Consider tracking elements from i onward by
# following the mapping until the starting index is reached again.

def cycles(L):
    n = len(L)
    result = {}



    for start_node in range(n):
        cycle = []
        current_node = start_node
        
        while True:
            current_node = L[current_node]
            cycle.append(current_node)
            if current_node == start_node:
                break
        
        result[start_node] = cycle
    
    return result
    # REPLACE THE RETURN STATEMENT ABOVE WITH YOUR CODE
