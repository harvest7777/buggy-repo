from math_utils import sum_evens

def test_sum_evens_basic():
    assert sum_evens([1, 2, 3, 4]) == 6  # 2+4=6 — FAILS on main

def test_sum_evens_empty():
    assert sum_evens([]) == 0             # passes on both

def test_sum_evens_all_odd():
    assert sum_evens([1, 3, 5]) == 0      # passes on both (wrong for wrong reasons on main)

def test_sum_evens_negative():
    assert sum_evens([-2, -1, 0, 1]) == -2  # FAILS on main
