# 01 · Count positive integers

A loop visits each item. A condition decides whether to act on it.

```python
for num in [2, 5, 8, 11]:
    if num % 2 == 0:
        print(num)
```

The remainder is zero for 2 and 8, so those two numbers print. Printing displays a value. Returning makes a value available to the caller and ends the function.

Write count_positive(numbers) in lesson_01.py using a loop and condition. Return a count. Zero does not count. Repeated positive values count separately.

| Input | Expected |
| --- | --- |
| [3, -1, 0, 7, 2] | 3 |
| [-2, -5, 0] | 0 |
| [] | 0 |

Review after solving — Why would returning inside the loop be risky?
