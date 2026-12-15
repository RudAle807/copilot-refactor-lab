import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([5, 1, 3, 1, 2], [1, 1, 2, 3, 5]),
    ],
)
def test_bubble_sort(items, expected):
    original = items.copy()

    result = bubble_sort(items)

    assert result == expected
    assert result is not items
    assert items == original


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([-2, 0, 3], 13),
    ],
)
def test_sum_of_squares(values, expected):
    original = values.copy()

    assert sum_of_squares(values) == expected
    assert values == original
