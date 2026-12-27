"""
Baseline exercise: count the frequency of each number in a list.

Task:
    Implement frequency_count(numbers) so it returns a dictionary where each
    distinct number maps to the number of times it appears.

Constraints:
    - Do not use collections.Counter.
    - Preserve the first-appearance order of keys (normal Python dicts do this).
    - Handle an empty list.

Example:
    frequency_count([1, 2, 2, 3, 3, 3, 4])
    # {1: 1, 2: 2, 3: 3, 4: 1}

Try this independently before asking an AI assistant for a solution.
"""

def frequency_count(numbers):
    # TODO: Implement the frequency-counting logic.
    pass


if __name__ == "__main__":
    assert frequency_count([]) == {}
    assert frequency_count([5]) == {5: 1}
    assert frequency_count([1, 2, 2, 3, 3, 3, 4]) == {
        1: 1,
        2: 2,
        3: 3,
        4: 1,
    }
    assert frequency_count([0, -1, 0, -1, -1]) == {
        0: 2,
        -1: 3,
    }

    print("All baseline checks passed.")
