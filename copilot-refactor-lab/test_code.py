from main import bubble_sort, sum_of_squares


def test_bubble_sort_sorts_values():
    assert bubble_sort([3, -1, 2, 2]) == [-1, 2, 2, 3]


def test_bubble_sort_returns_a_new_list_without_mutating_input():
    items = [3, 1, 2]

    result = bubble_sort(items)

    assert result == [1, 2, 3]
    assert items == [3, 1, 2]
    assert result is not items


def test_bubble_sort_empty_input():
    assert bubble_sort([]) == []


def test_sum_of_squares():
    assert sum_of_squares([1, -2, 3]) == 14


def test_sum_of_squares_empty_input():
    assert sum_of_squares([]) == 0