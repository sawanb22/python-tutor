# 01 · Count positive integers

A loop visits each item. A condition decides whether to act on it.

```python
for num in [2, 5, 8, 11]:
    if num % 2 == 0:
        print(num)
```

The remainder is zero for 2 and 8, so those two numbers print. Printing displays a value. Returning makes a value available to the caller and ends the function.

## Worked example · count passing scores

A list holds multiple values. A variable named count tracks how many scores qualify. Start at zero because we have checked no scores yet.

```python
def count_passes(scores):
    count = 0
    for score in scores:
        if score >= 50:
            count += 1
    return count

print(count_passes([42, 50, 81, 35]))  # 2
```

The function receives the list as scores. Each iteration assigns the next value to score. The condition includes 50. Adding one for each passing score gives running counts of 0, 1, 2, 2. The return line aligns with for so the loop finishes first. An empty list skips the loop and returns zero.

This single scan visits each item once. Doubling the list doubles the number of checks.

## Your exercise

Write count_positive(numbers) in lesson_01.py using a loop and condition. Return a count. Zero does not count. Repeated positive values count separately.

| Input | Expected |
| --- | --- |
| [3, -1, 0, 7, 2] | 3 |
| [-2, -5, 0] | 0 |
| [] | 0 |

Review after solving — Why would returning inside the loop be risky?
