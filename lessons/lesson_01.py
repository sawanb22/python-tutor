def count_positive(numbers):
    """Return how many integers are strictly above zero. An empty list gives 0."""
    counter = 0
    for num in numbers:
        if num > 0:
            counter += 1
    return counter
