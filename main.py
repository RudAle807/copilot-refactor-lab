def bubble_sort(items):
	"""Return a new list sorted in ascending order without modifying items."""
	result = list(items)
	end = len(result) - 1
	while end > 0:
		last_swap = 0
		for index in range(end):
			if result[index] > result[index + 1]:
				result[index], result[index + 1] = result[index + 1], result[index]
				last_swap = index + 1
		if last_swap == 0:
			break
		end = last_swap - 1
	return result


def sum_of_squares(values):
	"""Return the sum of the squares of values."""
	return sum(value * value for value in values)
