"""Sorting and numeric utility functions."""


def bubble_sort(items):
    """Return a new list containing the items in ascending order.

    Args:
        items: An iterable of mutually comparable values.

    Returns:
        A new list with the values sorted in ascending order.
    """
    # This function has been refactored.
    return sorted(items)


def sum_of_squares(numbers):
    """Return the sum of the squares of the values in numbers.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each value multiplied by itself.
    """
    # This function has been simplified.
    return sum(n * n for n in numbers)