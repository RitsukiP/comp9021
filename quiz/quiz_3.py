# Written by *** for COMP9021


# Write a function travel(s) that
# interprets a sequence of compass directions
# (given as a space-separated string),
# encodes the sequence numerically,
# and then traces the path on a grid.
#
# The argument s is a string that is possibly empty
# and has at most 9 directions.
#
# Each direction is mapped to a number 1–8:
# N=1, NE=2, E=3, SE=4, S=5, SW=6, W=7, NW=8.
#
# Step 1: The sequence of directions is first converted
# into a base-9 number (since 9 is larger than the
# maximum code value 8).
#
# Step 2: The same number is then interpreted in base-10.
#
# Step 3: The directions are simulated as moves on a grid:
#    - Starting at (0, 0),
#    - Each direction moves one step in its compass direction,
#    - Each visited location is recorded with the step number.
#
# The path creation stops as soon as the next location
# would already have been visited. A message is then printed
# indicating how many moves were performed.
# The word "move" is written in singular if exactly one move
# was completed, and in plural ("moves") otherwise.
#
# Finally, the function prints a simple text-based map
# of the visited path:
#   - The output uses the minimal number of lines,
#   - The drawing is shifted as far left as possible,
#   - No line has any trailing spaces,
#   - Each cell shows the step number when it was first visited,
#   - Empty cells are shown as spaces.
#
# Example 1 (all moves completed):
# travel("N SE S") prints
# Base-9 encoding of moves: 145
# In base-10, this number is 122.
#
# Path of travel (numbers show step order):
# 1
# 02
#  3
#
# Example 2 (not all moves completed):
# travel("N W S E") prints
# Base-9 encoding of moves: 1753
# In base-10, this number is 1344.
# I could perform only 3 moves.
#
# Path of travel (numbers show step order):
# 21
# 30
#
# (The fourth move E is not performed, since it would
# return to an already visited location.)
#
# Hint: One might consider representing the grid as a list of lists,
# but a much better approach is to use dictionaries:
#   - One dictionary, keyed by (y, x) coordinates,
#     maps each visited location to its step number,
#   - Another dictionary, keyed by y-coordinate,
#     tracks the maximum x reached in each row.
# Indeed, in this exercise, the path is guaranteed to fit within a 10×10 grid, 
# so storage and efficiency are not critical, but in a more general case
# where the paths could be very long, with no upper bound on their length,
# using dictionaries in this way would be much more convenient and scalable.


def travel(s):
    direction_dict = {
        'N': 1,
        'NE': 2,
        'E': 3,
        'SE': 4,
        'S': 5,
        'SW': 6,
        'W': 7,
        'NW': 8
    }
    # Step 1
    mv_act = s.split()      # split & get instruction
    mv_code = []
    for x in mv_act:
        mv_code.append(direction_dict[x])
    mv_str = [str(x) for x in mv_code]
    base9out = ''.join(mv_str)
    print(f"Base-9 encoding of moves: {base9out}")

    # Step 2
    base10out = 0
    l = len(mv_code)
    for i in range(l):
        base10out += mv_code[i] * 9 ** (l-i-1)
    print(f"In base-10, this number is {base10out}.")

    # Step 3
    mv_dict = {
        1: (0, 1),   # N
        2: (1, 1),   # NE
        3: (1, 0),   # E
        4: (1, -1),  # SE
        5: (0, -1),  # S
        6: (-1, -1), # SW
        7: (-1, 0),  # W
        8: (-1, 1)   # NW
    }
    
    x, y = 0, 0
    visited = {(0, 0): 0}  # Dictionary to track visited locations and step numbers
    step_count = 0
    
    # Simulate the path
    for move_code in mv_code:
        dx, dy = mv_dict[move_code]
        next_x, next_y = x + dx, y + dy
        
        if (next_x, next_y) in visited:
            # Stop here - next move would revisit a location
            if step_count == 1:
                print(f"I could perform only {step_count} move.")
            else:
                print(f"I could perform only {step_count} moves.")
            break
        else:
            # Move to next position and record it
            step_count += 1
            x, y = next_x, next_y
            visited[(x, y)] = step_count
    else:
        # All moves completed successfully
        if step_count == 1:
            print(f"I could perform {step_count} move.")
        else:
            print(f"I could perform {step_count} moves.")
    
    # Render the grid
    print("\nPath of travel (numbers show step order):")
    
    if not visited:
        return
    
    # Find the bounds of the grid
    y_coords = [coord[1] for coord in visited.keys()]
    x_coords = [coord[0] for coord in visited.keys()]
    
    min_y, max_y = min(y_coords), max(y_coords)
    min_x, max_x = min(x_coords), max(x_coords)
    
    # Create grid representation
    for y in range(max_y, min_y - 1, -1):  # Start from top (highest y)
        row = ""
        for x in range(min_x, max_x + 1):
            if (x, y) in visited:
                row += str(visited[(x, y)])
            else:
                row += " "
        # Remove trailing spaces and print the row
        print(row.rstrip())

# POSSIBLY DEFINE HELPER FUNCTIONS
