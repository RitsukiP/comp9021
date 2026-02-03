import string
from itertools import cycle

def f(height):
    it = cycle(string.digits)
    
    for row in range(height):
        line = ""
        for col in range(2 * row + 1):      # number of elements = 2 * row + 1

