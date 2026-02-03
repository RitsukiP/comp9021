# Written by ***s for COMP9021


# Write a program that:
# 1. Reads two integers from the user: a random seed and a strictly
#    positive density value.
# 2. Generates a 10x10 grid of '*' and ' ' (space) characters using
#    the given seed and density. Each cell contains '*' with
#    probability 1 - 1/density and ' ' otherwise.
# 3. Displays the generated grid.
# 4. Computes and prints the area of the largest parallelogram with
#    horizontal top sides. The parallelogram may have straight,
#    left-slanted, or right-slanted sides.
# 5. If no parallelogram exists, prints an appropriate message.
#
# Notes:
# - Steps 1, 2, and 3 are already implemented in the provided stub.
#   Only steps 4 and 5 need be implemented.
# - Implement the function size_of_largest_parallelogram() and, if
#   necessary, any helper functions to compute the largest area.
# - The grid is available as a list of lists called `grid`.
# - Do not modify the grid generation code.
#
# Definition of a parallelogram:
# - A parallelogram consists of a line with at least 2 consecutive '*',
#   with at least one line below that has the same number of consecutive '*'.
# - All those lines are aligned vertically (rectangle), e.g.:
#       ***
#       ***
#       ***
#       ***
# - Or consecutive lines move to the left by one position, e.g.:
#       ***
#      ***
#     ***
#    ***
# - Or consecutive lines move to the right by one position, e.g.:
#       ***
#        ***
#         ***
#          ***
#
# Hints:
# - Consider each possible top row segment as a potential top side.
# - For each segment, check how far it can extend downwards
#   in each direction while keeping the parallelogram shape.
# - Keep track of the maximum area found.


from random import seed, randrange
import sys


dim = 10

def display_grid():
    print(' ', '-' * (2 * dim + 3))
    for row in grid:
        print('  |', *row, '|') 
    print(' ', '-' * (2 * dim + 3))

def size_of_largest_parallelogram():
    max_area = 0

    for top_row in range(dim):
        segments = find_segments(top_row)

        # for each segment, try to find 3 types of paras
        for start_col, width in segments:
            # Try all possible widths from 2 to width
            for w in range(2, width + 1):
                # Try all possible starting positions within the segment
                for offset in range(width - w + 1):
                    actual_start = start_col + offset

                    # Try straight down (rectangle)
                    height = extend_para(top_row, actual_start, w, 0)
                    max_area = max(max_area, w * height)

                    # Try left-slanted
                    height = extend_para(top_row, actual_start, w, -1)
                    max_area = max(max_area, w * height)

                    # Try right-slanted
                    height = extend_para(top_row, actual_start, w, 1)
                    max_area = max(max_area, w * height)

    return max_area
    # REPLACE PASS ABOVE WITH YOUR CODE

# POSSIBLY DEFINE OTHER FUNCTIONS
def find_segments(row):
    segments = []
    col = 0
    while col < dim:
        if grid[row][col] == '*':
            start = col
            while col < dim and grid[row][col] == '*':
                col += 1
            width = col - start
            if width >= 2:      # form a minimal parallelogram
                segments.append((start, width))
        else:
            col += 1
    return segments

def extend_para(top_row, start_col, width, shift):
    # try to find a maximum para that exists
    height = 1
    current_row = top_row + 1
    current_start = start_col + shift

    # check if the width para is permitted to place
    while current_row < dim:
        if current_row < 0 or current_start + width > dim or current_start < 0:
            break       # impossible to place
        elif all(grid[current_row][current_start + i] == '*' for i in range(width)):
            height += 1
            current_row += 1
            current_start += shift
        else:
            break
    if height == 1:
        return 0
    return height



try: 
    for_seed, density = (int(x) for x in input('Enter two integers, the second '
                                               'one being strictly positive: '
                                              ).split()
                    )
    if density <= 0:
        raise ValueError
except ValueError:
    print('Incorrect input, giving up.')
    sys.exit()

seed(for_seed)
grid = [[{0: ' ', 1: '*'}[randrange(density) != 0]
             for _ in range(dim)
        ] for _ in range(dim)
       ]
print('Here is the grid that was generated:')
display_grid()
size = size_of_largest_parallelogram()

# ADD CODE HERE
if not size:
    print("There is no parallelogram with horizontal sides.")
else:
    print(f"The largest parallelogram with horizontal sides has a size of {size}.")