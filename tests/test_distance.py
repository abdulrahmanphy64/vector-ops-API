import math
from vector_distance.compute_distance import compute_distance

def test_standard_distance():
    a = [3,4]
    b = [0,0]
    assert compute_distance(a,b) == 5

def test_negative_number():
    a = [-1,-2]
    b = [2,2]
    expected = math.sqrt(((-1 -2)**2) + ((-2 -2 ) **2))
    assert compute_distance(a,b) == expected

def test_identical_list():
    a = [10,20,30]
    b = [10,20,30]
    assert compute_distance(a,b) == 0