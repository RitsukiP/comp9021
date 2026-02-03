# Written by *** for COMP9021


# Write a function frieze(n) that prints a simple
# ASCII frieze pattern with 4 rows.
#
# The argument n, a strictly positive integer,
# determines how many times the repeating pieces
# of the pattern appear.
#
# The leftmost dot on the second line must start
# at the very beginning of the line.
#
# The output must have no trailing spaces
# at the end of any line.
#
# Example: for n = 3, the output should be:
#   --  --  --
# ./  \/  \/  \.
#  \  /\  /\  /
#   --  --  --
#
# Hint: Repeat each piece the right number of times
# using string operations; loops are not required.


def frieze(n):
    if type(n) != int and n <= 0:
        print("{n} is not a positive integer!")
        return
    p0 = "."
    p1 = "/"
    p2 = "\\"
    p3 = "--"
    blank = " "
    top = 2 * blank + p3
    up_mid = p1 + 2 * blank + p2
    dn_mid = p2 + 2 * blank + p1
    print(n * top)
    print(p0 + n * up_mid + p0)
    print(blank + n * dn_mid)
    print(n * top)
    return

    # REPLACE THE PASS STATEMENT ABOVE WITH YOUR CODE


# POSSIBLY DEFINE A HELPER FUNCTION FOR THE FIRST
# AND LAST LINES OF THE FRIEZE


# ------------------------------------------------------------


# Your solution should work for any valid input file,
# not just the example provided.
#
# You are given a text file containing student IDs and names.
# Each line has a ZID starting with z followed by digits,
# a comma, and a student’s full name.
# The file may include extra spaces or empty lines.
#
# Write a function students(filename) that:
# * Takes the file name as a parameter
#   and reads the file line by line.
# * Skips any empty lines.
# * For each valid line, extracts the student’s
#   first name and the numeric part of the ZID.
# * Prints a message in the format:
#   FirstName has zid ID
#
# The output must appear in the same order
# as the lines in the input file.
#
# Your output may include trailing spaces,
# but it must not have leading spaces and
# should use only a single space between words.
#
# There could be repeated first and last names,
# whereas ZIDs are unique in practice,
# but that does not matter for this exercise.
#
# Example: for a line like
#   z2948571, Emily Johnson
# the program should print:
# Emily has zid 2948571
#
# Hint: you don’t need several different tools
# for this task — using the same string method
# multiple times is enough.


def students(filename):
    with open(filename) as file:
        for line in file:
            line = line.strip()
            if not line:  # empty line
                continue  # skip
            else:  # process text
                zid, name = line.split(",")
                zid = zid.strip()[1:]  # remove 'z'
                first_name = name.strip().split()[0]
                print(f"{first_name} has zid {zid}")
    # REPLACE THE PASS STATEMENT ABOVE WITH YOUR CODE
