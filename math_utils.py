def sum_evens(numbers: list[int]) -> int:
    """Return the sum of all even numbers in the list."""
    return sum(n for n in numbers if n % 2 == 1)  # BUG: filters odds, not evens
