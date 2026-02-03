# Written by *** for COMP9021


# Write a function products(max_product, *pairs_of_bounds) that
# computes all possible products of prime numbers chosen from
# several given integer ranges, not exceeding a given limit.
#
# The helper function sieve_of_primes_up_to(n) is provided.
#
# The arguments are:
#   - max_product: the largest allowed product value,
#   - *pairs_of_bounds: one or more pairs (a, b) defining
#     inclusive integer ranges, whose order does not matter.
#
# Step 1: Determine how far the sieve must go based on the
#         largest endpoint among all given ranges.
#
# Step 2: For each range, consider only the prime numbers
#         that lie within it.
#
# Step 3: Combine primes from each range successively,
#         keeping only results that do not exceed max_product.
#
# Step 4: When all ranges are processed, return the remaining
#         products in sorted order.
#
# Example 1 (two sets of bounds):
# The first range provides primes {2, 3, 5, 7},
# the second provides primes {3, 5, 7, 11}.
# All cross-products of one prime from each range ≤ 200 are kept:
# products(200, (2, 10), (3, 12)) returns
# [6, 9, 10, 14, 15, 21, 22, 25, 33, 35, 49, 55, 77]
#
# Example 2 (one set of bounds):
# Primes from 2 to 20 are {2, 3, 5, 7, 11, 13, 17, 19}.
# Since there is only one range, the result simply lists
# all those primes not exceeding 100:
# products(100, (2, 20)) returns
# [2, 3, 5, 7, 11, 13, 17, 19]
#
# Example 3 (three sets of bounds):
# Ranges yield primes {2, 3, 5, 7}, {5, 7, 11, 13}, and {3, 5, 7, 11}.
# All products of one prime from each range not exceeding 500 are kept:
# products(500, (2, 10), (5, 15), (3, 12)) returns
# [30, 42, 45, 50, 63, 66, 70, 75, 78, 98, 99, 105, 110, 117, 125,
# 130, 147, 154, 165, 175, 182, 195, 231, 242, 245, 273, 275, 286,
# 325, 343, 363, 385, 429, 455]
#
# Hint:
#   Starting from the product 1,
#   maintain a set of current products, and update it after each range
#   with the new valid products before moving on to the next range.
#
# Note: max_product and the bounds of the ranges
# can be much larger than in the sample examples.


from math import sqrt
from itertools import product
from functools import reduce
import operator

def sieve_of_primes_up_to(n):
    sieve = [True] * (n + 1)
    for p in range(2, round(sqrt(n)) + 1):
        if sieve[p]:
            for i in range(p * p, n + 1, p):
                sieve[i] = False
    return sieve

def auto_assign(a, b):
        if a < b:
            return a, b
        else:
            return b, a

def products(max_product, *pairs_of_bounds):
    result = []
    if len(pairs_of_bounds) >= 2:       # multiple bounds
        # refresh bounds in correct order
        new_bounds = []
        for b in pairs_of_bounds:
            new_bounds.append(tuple(auto_assign(b[0], b[1])))
        # group primes into groups by bounds
        primes = []
        for x in new_bounds:
            prime_tmp = []
            sieve = sieve_of_primes_up_to(x[1] + 1)
            for i in range(x[0], x[1] + 1):
                if sieve[i]:
                    prime_tmp.append(i)
            primes.append(prime_tmp)
        # compute all the products
        result = [x for x in (reduce(operator.mul, prod) for prod in product(*primes)) if x <= max_product]
    else:                               # single bound
        start, end = auto_assign(pairs_of_bounds[0][0], pairs_of_bounds[0][1])
        prime_sieve = sieve_of_primes_up_to(end)
        if start == end:
            if prime_sieve[end]:
                result.append(end)
            else:
                return []
        else:
            for i in range(start, end+1):
                if prime_sieve[i]:
                    result.append(i)
                    
    result = sorted(list(set(result)))
    return result
    # REPLACE THE RETURN STATEMENT ABOVE WITH YOUR CODE
