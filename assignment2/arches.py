# Part 1. Open Meanders
class OpenMeanderError(Exception):
    def __init__(self, error_type="notpermut"):
        self.error_type = error_type
    def __str__(self):
        if self.error_type == "notdefine":
            return "Does not define an open meander"
        return "Not a permutation of {1, ..., n} for some n ≥ 2"


class OpenMeander:
    def __init__(self, *args):
        if len(args) < 2:
            raise OpenMeanderError()
        self.sequence = list(args)
        n = len(self.sequence)      # length of permutation

        expected, actual = set(range(1, n + 1)), set(self.sequence)
        if actual != expected:
            raise OpenMeanderError()
        
        # record start point and end point (for confirm dyck word "1")
        self.start_pt, self.end_pt = self.sequence[0], self.sequence[-1]

        # initialise empty dyck word extension
        self.up_dyck, self.dn_dyck = [0] * n, [0] * n
        
        # check interval crossing
        def interval_cross(a1, b1, a2, b2):
            # find from arcs (a1, b1) and (a2, b2)
            return (a1 < a2 < b1 < b2) or (a2 < a1 < b2 < b1)

        # build upper and lower arcs from consecutive entries
        upper_arcs, lower_arcs = [], []
        for i in range(0, n-1):             # a1, a2, ..., an
            start, end = self.sequence[i], self.sequence[i+1]
            arc = (min(start, end), max(start, end))

            is_upper = (i % 2 == 0)         # 0, 2, 4, ... --> up
            if is_upper:
                upper_arcs.append(arc)
            else:
                lower_arcs.append(arc)
        
        # save the arc stacks
        self.upper_arcs, self.lower_arcs = upper_arcs, lower_arcs

        # check intersections in upper arcs
        valid = True
        for i in range(len(upper_arcs)):
            for j in range(i):
                if interval_cross(upper_arcs[i][0], upper_arcs[i][1],
                                  upper_arcs[j][0], upper_arcs[j][1]):
                    valid = False
                    break
            if not valid:
                break

        # check intersections in lower arcs
        if valid:
            for i in range(len(lower_arcs)):
                for j in range(i):
                    if interval_cross(lower_arcs[i][0], lower_arcs[i][1],
                                      lower_arcs[j][0], lower_arcs[j][1]):
                        valid = False
                        break
                if not valid:
                    break

        # print arcs each time an instance is created
        # print("upper_arcs =", upper_arcs)
        # print("lower_arcs =", lower_arcs)

        if not valid:
            raise OpenMeanderError("notdefine")

    @property
    def extended_dyck_word_for_upper_arches(self):
        # construct the body part
        for arc in self.upper_arcs:
            upside, downside = arc[0], arc[1]
            self.up_dyck[upside-1], self.up_dyck[downside-1] = "(", ")"
        # replace start / end point
        for arc in self.lower_arcs:
            upside, downside = arc[0], arc[1]
            if upside == self.start_pt:
                self.up_dyck[upside-1] = "1"
            if downside == self.start_pt:
                self.up_dyck[downside-1] = "1"
            if upside == self.end_pt:
                self.up_dyck[upside-1] = "1"
            if downside == self.end_pt:
                self.up_dyck[downside-1] = "1"

        return "".join(self.up_dyck)
    
    @property
    def extended_dyck_word_for_lower_arches(self):
        for arc in self.lower_arcs:
            upside, downside = arc[0], arc[1]
            self.dn_dyck[upside-1], self.dn_dyck[downside-1] = "(", ")"
        # replace start / end point
        for arc in self.upper_arcs:
            upside, downside = arc[0], arc[1]
            if upside == self.start_pt:
                self.dn_dyck[upside-1] = "1"
            if downside == self.start_pt:
                self.dn_dyck[downside-1] = "1"
            if upside == self.end_pt:
                self.dn_dyck[upside-1] = "1"
            if downside == self.end_pt:
                self.dn_dyck[downside-1] = "1"
        
        return "".join(self.dn_dyck)
    
    def draw(self, filename, scale=1):
        n = len(self.sequence)
        s = float(scale)

        # helper to check membership of a point in arcs
        def in_arcs(pt, arcs):
            for a, b in arcs:
                if pt == a or pt == b:
                    return True
            return False

        half = s / 2.0

        with open(filename, "w", encoding="utf-8") as f:
            f.write("\\documentclass[10pt]{article}\n")
            f.write("\\usepackage{tikz}\n")
            f.write("\\usepackage[margin=0cm]{geometry}\n")
            f.write("\\pagestyle{empty}\n\n")
            f.write("\\begin{document}\n\n")
            f.write("\\vspace*{\\fill}\n")
            f.write("\\begin{center}\n")
            f.write(f"\\begin{{tikzpicture}}[x={s:.1f}cm, y={s:.1f}cm, very thick]\n")

            # baseline extends one unit beyond each end: from 0 to n+1
            f.write(f"\\draw (0,0) -- ({n+1},0);\n")

            # draw vertical small segments at start and end points
            for pt in (self.start_pt, self.end_pt):
                # if the point belongs to an upper arc, draw the small segment downward,
                # otherwise draw it upward
                if in_arcs(pt, self.upper_arcs):
                    yoff = -half
                else:
                    yoff = half
                f.write(f"\\draw ({pt},0) -- ({pt},{yoff:.1f});\n")

            # draw arcs for every consecutive pair in the original sequence order
            # radius is half the distance between endpoints and is printed with one decimal
            for i in range(0, n-1):
                a = self.sequence[i]
                b = self.sequence[i+1]
                radius = (b - a) / 2.0
                f.write(f"\\draw ({a},0) arc[start angle=180, end angle=0, radius={radius:.1f}];\n")

            f.write("\\end{tikzpicture}\n")
            f.write("\\end{center}\n")
            f.write("\\vspace*{\\fill}\n\n")
            f.write("\\end{document}\n")

# Part 2. Dyck Words and Arch Diagrams
class DyckWordError(Exception):
    def __init__(self, error_type="not_balanced"):
        self.error_type = error_type
    def __str__(self):
        if self.error_type == "empty_str":
            return "Expression should not be empty"
        if self.error_type == "not_all_parath":
            return "Expression can only contain '(' and ')'"
        if self.error_type == "not_balanced":
            return "Unbalanced parentheses in expression"
        return None


class DyckWord:
    def __init__(self, s):
        if not s:
            raise DyckWordError("empty_str")
        
        self.word = s
        if bool(set(s) - {'(', ')'}):
            raise DyckWordError("not_all_parath")
        def is_balanced(s):
            stack = []
            for char in s:
                if char == '(':
                    # Push opening bracket to stack
                    stack.append(char)
                elif char == ')':
                    # If we see a closing bracket but stack is empty,
                    # it means there is no matching opening bracket.
                    if not stack:
                        return False
                    # Found a match, remove the most recent '('
                    stack.pop()
                    
            # If stack is empty, all brackets were matched.
            # If stack has items, we have '(((' left over.
            return len(stack) == 0
        if not is_balanced(s):
            raise DyckWordError("not_balanced")
    def report_on_depths(self):
        depth_counts = {}
        current_depth = 0

        for char in self.word:
            if char == "(":
                depth_counts[current_depth] = depth_counts.get(current_depth, 0) + 1
                current_depth += 1
            elif char == ")":
                current_depth -= 1
        
        sorted_depths = sorted(depth_counts.keys())
        # formatted print
        for depth in sorted_depths:
            count = depth_counts[depth]
            if count == 1:
                print(f"There is 1 arch of depth {depth}.")
            else:
                print(f"There are {count} arches of depth {depth}.")
                
    def draw_arches(filename, scale=1):
        pass
    def colour_arches(filename, scale=1):
        pass