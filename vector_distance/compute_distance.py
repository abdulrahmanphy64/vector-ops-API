import math
def compute_distance(a,b):
    total = 0
    for x, y in zip(a,b):
        total += (x - y) ** 2
    
    return math.sqrt(total) 