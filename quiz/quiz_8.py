# Written by *** for COMP9021


# Write a program that models points, lines, and parallelograms
# in a 2D plane using object-oriented programming.
# Your implementation should:
# - Validate geometric consistency,
# - Represent shapes in human-readable form, and
# - Detect whether an additional line divides a parallelogram into two smaller parallelograms.
#
# The program does not require direct user input for this exercise.
# Instead, you will create and test objects directly in code.
# The following classes must be implemented:
# - Point(x, y)
#   Represents a point with integer coordinates.
# - Line(pt_1, pt_2)
#   Represents the infinite line passing through two distinct Point objects.
# - Parallelogram(line_1, line_2, line_3, line_4)
#   Represents a parallelogram defined by four Line objects.
#
# Validation Rules
# - Point:
#   Both arguments must be integers.
#   If not, raise a PointError:
#       Cannot create a Point: expected integer coordinates, got (...)
# - Line: Both arguments must be Point objects.
#   The two points must be distinct.
#   If either rule fails, raise a LineError:
#     Cannot create a Line: both arguments must be Point objects, got (...)
#   or
#     Cannot create a Line: both points are identical (A point with x = ... and y = ...)
# - Parallelogram:
#   A parallelogram must be created from exactly four Line objects.
#   Each of the four arguments must be a valid instance of Line,
#   and together they must define two pairs of distinct, parallel lines,
#   with at least one of these pairs being horizontal (slope 0) or vertical (slope ∞).
#   If either rule is violated, raise a ParallelogramError
#   with one of the following messages:
#   - If the arguments are invalid or the wrong number of lines are provided:
#         Cannot create a Parallelogram: expected ... Line objects, got 3 object(s) of type(s) (...)
#   - If the lines do not define a valid parallelogram
#     (for example, they are not parallel in pairs or coincide):
#         Cannot create a Parallelogram: lines do not define a parallelogram
#
# Each class must define both __repr__ and __str__ methods for user-friendly output.
# See the sample outputs.
#
# Within Parallelogram, implement the method
# divides_into_two_parallelograms(self, line)
# A line divides a parallelogram into two smaller parallelograms if:
# - It is parallel to one pair of opposite sides, and
# - Its intercept lies strictly between those of the two sides.
# Return True if both conditions are met; otherwise, return False.
#
# Notes:
# - You can assume that Parallelogram() will always be passed
#       at least 2 arguments.
# - You will likely need to use the type() function
#   together with the __name__ attribute of class objects.



# INSERT YOUR CODE HERE
from itertools import combinations

# ERROR CLASS
class PointError(Exception):
    def __init__(self, param_types):
        self.param = param_types
    def __str__(self):
        try:
            names = [t.__name__ for t in self.param]
            formatted = f"({', '.join(names)})"
        except Exception:
            formatted = str(self.param)
        return f"Cannot create a Point: expected integer coordinates, got {formatted}"

class LineError(Exception):
    def __init__(self, param_types, error_type="type_error"):
        self.param = param_types
        self.error_type = error_type
    def __str__(self):
        if self.error_type == "same_point":
            return f"Cannot create a Line: both points are identical (A point with x = {self.param.x} and y = {self.param.y})"
        try:
            names = [t.__name__ for t in self.param]
            formatted = f"({', '.join(names)})"
        except Exception:
            formatted = str(self.param)
        return f"Cannot create a Line: both arguments must be Point objects, got {formatted}"

class ParallelogramError(Exception):
    def __init__(self, expected=None, got_count=None, types_formatted=None, error_type="type_error"):
        self.expected = expected
        self.got_count = got_count
        self.types = types_formatted
        self.error_type = error_type
    def __str__(self):
        if self.error_type == "lines_notdefine":
            return "Cannot create a Parallelogram: lines do not define a parallelogram"
        return f"Cannot create a Parallelogram: expected {self.expected} Line objects, got {self.got_count} object(s) of type(s) ({self.types})"

# class definition
class Point:
    def __init__(self, x, y):
        if type(x) is not int or type(y) is not int:
            raise PointError((type(x), type(y)))
        self.x = x
        self.y = y
    def __repr__(self):
        return f"Point({self.x}, {self.y})"
    def __str__(self):
        return f"A point with x = {self.x} and y = {self.y}"

class Line:
    def __init__(self, pt_1, pt_2):
        if type(pt_1) is not Point or type(pt_2) is not Point:
            raise LineError((type(pt_1), type(pt_2)))
        if pt_1.x == pt_2.x and pt_1.y == pt_2.y:
            raise LineError(pt_1, error_type="same_point")
        self.pt1 = pt_1
        self.pt2 = pt_2
    def __repr__(self):
        return f"Line(Point({self.pt1.x}, {self.pt1.y}), Point({self.pt2.x}, {self.pt2.y}))"
    def __str__(self):
        return f"A line passing through:\n  - A point with x = {self.pt1.x} and y = {self.pt1.y}\n  - A point with x = {self.pt2.x} and y = {self.pt2.y}"

class Parallelogram:
    def __init__(self, *lines):
        # how many params were supplied
        len_num = len(lines)

        # formatted: show the type name of each param in order, e.g. "Line, Line, Point, Point"
        try:
            types_list = [("Line" if isinstance(obj, Line) else type(obj).__name__) for obj in lines]
            formatted = ", ".join(types_list)
        except Exception:
            formatted = ", ".join(type(obj).__name__ for obj in lines)

        # Validate that exactly 4 Line objects were provided (type error)
        if len_num != 4 or not all(isinstance(obj, Line) for obj in lines):
            raise ParallelogramError(4, len_num, formatted)

        # compute slope (0 for horizontal, inf for vertical)
        def slope(line):
            x1, y1 = line.pt1.x, line.pt1.y
            x2, y2 = line.pt2.x, line.pt2.y
            dx = x2 - x1
            dy = y2 - y1
            if dx == 0:
                return float('inf')
            if dy == 0:
                return 0.0
            return dy / dx

        # check if two infinite lines coincide (colinear)
        def coincident(l1, l2):
            # slopes must be equal
            s1 = slope(l1)
            s2 = slope(l2)
            if s1 != s2:
                return False
            # check if a point from l1 lies on l2: (p - q1) x (q2 - q1) == 0
            p = l1.pt1
            q1 = l2.pt1
            q2 = l2.pt2
            return (p.x - q1.x) * (q2.y - q1.y) == (p.y - q1.y) * (q2.x - q1.x)

        # compute slopes
        slopes = [slope(l) for l in lines]

        # compute intercepts corresponding to slopes (x for vertical, y-intercept otherwise)
        def intercept_for(l, s):
            if s == float('inf'):
                return l.pt1.x
            return l.pt1.y - s * l.pt1.x

        intercepts = [intercept_for(l, s) for l, s in zip(lines, slopes)]

        valid = False
        for (i, j) in combinations(range(4), 2):
            # first pair indices i, j; second pair are the remaining
            others = [k for k in range(4) if k not in (i, j)]
            a, b = lines[i], lines[j]
            c, d = lines[others[0]], lines[others[1]]
            s_ab = slopes[i]
            s_cd = slopes[others[0]]

            # check parallel within pairs
            if s_ab == s_cd and s_ab == slopes[j] and s_cd == slopes[others[1]]:
                # ensure pairs are of distinct slopes (opposite sides)
                # Actually require the two pair slopes to be different
                if s_ab == s_cd:
                    # if all slopes equal then can't form parallelogram
                    continue

            # simpler: check slopes equal within each pair
            if slopes[i] == slopes[j] and slopes[others[0]] == slopes[others[1]]:
                s1 = slopes[i]
                s2 = slopes[others[0]]
                # slopes must be different
                if s1 == s2:
                    continue
                # lines in a pair must be distinct (not coincident)
                if coincident(lines[i], lines[j]) or coincident(lines[others[0]], lines[others[1]]):
                    continue
                # at least one pair horizontal (0) or vertical (inf)
                if not (s1 == 0.0 or s1 == float('inf') or s2 == 0.0 or s2 == float('inf')):
                    continue
                valid = True
                break

        if not valid:
            raise ParallelogramError(error_type="lines_notdefine")

        # store the lines and their slope/intercept metadata
        self.lines = lines
        self.slopes = slopes
        self.intercepts = intercepts
    def __repr__(self):
        parts = [repr(l) for l in self.lines]
        sep = ",\n" + " " * 14
        close_indent = " " * 13
        inner = sep.join(parts)
        return f"Parallelogram({inner}\n{close_indent})"
    def __str__(self):
        parts = []
        for l in self.lines:
            part = "  * A line passing through:\n"
            part += f"    - A point with x = {l.pt1.x} and y = {l.pt1.y}\n"
            part += f"    - A point with x = {l.pt2.x} and y = {l.pt2.y}"
            parts.append(part)
        output = "A parallelogram built from:\n" + "\n".join(parts)
        return output
    def divides_into_two_parallelograms(self, line):
        # validate input
        if not isinstance(line, Line):
            return False

        # compute slope and intercept for the candidate line only
        x1, y1 = line.pt1.x, line.pt1.y
        x2, y2 = line.pt2.x, line.pt2.y
        dx = x2 - x1
        dy = y2 - y1
        if dx == 0:
            s_line = float('inf')
        elif dy == 0:
            s_line = 0.0
        else:
            s_line = dy / dx

        if s_line == float('inf'):
            b_new = line.pt1.x
        else:
            b_new = line.pt1.y - s_line * line.pt1.x

        # gather the two unique slopes from the parallelogram (use precomputed self.slopes)
        uniq = []
        for s in self.slopes:
            if s not in uniq:
                uniq.append(s)

        if len(uniq) != 2:
            return False

        # the dividing line must be parallel to one of the two slope groups
        if s_line not in uniq:
            return False

        # find the pair in the parallelogram with matching slope
        pair_indices = [i for i, s in enumerate(self.slopes) if s == s_line]
        if len(pair_indices) != 2:
            return False

        b1 = self.intercepts[pair_indices[0]]
        b2 = self.intercepts[pair_indices[1]]

        lo = min(b1, b2)
        hi = max(b1, b2)
        return (lo < b_new) and (b_new < hi)

