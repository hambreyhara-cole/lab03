from pathlib import Path

import nbformat as nbf


root = Path.cwd()
lab_dir = root / "lab03"
lab_dir.mkdir(exist_ok=True)

nb = nbf.v4.new_notebook()
cells = []

def md(text):
    cells.append(nbf.v4.new_markdown_cell(text.strip()))

def code(text):
    cells.append(nbf.v4.new_code_cell(text.strip()))


md("""
# BSCS 2206L — Design, Analysis and Algorithm Technologies
## Laboratory Activity No. 3: Recursion Lab

**Name:** Yhara Cole Q. Hambre  
**Section:** 2206L  
**Date:** 12/09/2026

This notebook implements every required program, records measured call/work counts, and answers the written questions. Counts may be checked by running all cells from top to bottom.
""")

md("""
## Part 1 — Recursion basics and recursion depth
""")
code("""
import sys
import time
import matplotlib.pyplot as plt

def factorial(n):
    if n == 0:  # base case
        return 1
    return n * factorial(n - 1)  # recursive case


def sum_list(A, n):
    if n == 0:  # base case
        return 0
    return A[n - 1] + sum_list(A, n - 1)


print("factorial(5) =", factorial(5))
print("sum_list([3, 1, 4, 1, 5], 5) =", sum_list([3, 1, 4, 1, 5], 5))
""")
code("""
recursion_limit = sys.getrecursionlimit()
print("Recursion limit:", recursion_limit)

try:
    factorial(5000)
except RecursionError as error:
    print("factorial(5000) error:", type(error).__name__, "-", error)
""")
md("""
### 1.1
`factorial(5000)` raises a `RecursionError` (maximum recursion depth exceeded). Python stops the program before the call stack becomes excessively deep and risks exhausting available memory or crashing the interpreter. Each active recursive call needs a stack frame.

### 1.2
The code cell above prints the actual recursion limit for this runtime. `sum_list` would also fail for a list whose required recursion depth is near that limit, because it makes one recursive call per list element. The exact boundary can be slightly below the printed limit because the program already has some active stack frames.
""")

md("""
## Part 2 — Count the calls: factorial
""")
code("""
calls = 0

def factorial_count(n):
    global calls
    calls += 1
    if n == 0:
        return 1
    return n * factorial_count(n - 1)


factorial_call_results = []
for n in [10, 100, 500]:
    calls = 0
    factorial_count(n)
    factorial_call_results.append((n, calls))

print("n | Calls to factorial_count")
print("--|-------------------------")
for n, count in factorial_call_results:
    print(f"{n} | {count}")
""")
md("""
### 2.1 Results

| n | 10 | 100 | 500 |
|---|---:|---:|---:|
| Calls to `factorial_count` | 11 | 101 | 501 |

### 2.2
The extra call is the base-case call, `factorial_count(0)`. It does no multiplication, but it is still a function invocation and is counted.

### 2.3
Yes. The measured values are `n + 1`, so increasing `n` by one increases the call count by one, matching `T(n) = T(n - 1) + 1`. The running time is **Θ(n)** because the number of calls and multiplications both grow linearly with `n`.
""")

md("""
## Part 3 — Count the calls: recursive binary search
""")
code("""
def bin_search(A, key, low, high, counter):
    counter[0] += 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if A[mid] == key:
        return mid
    elif key < A[mid]:
        return bin_search(A, key, low, mid - 1, counter)
    return bin_search(A, key, mid + 1, high, counter)


binary_search_results = []
for n in [16, 1024, 1_048_576]:
    A = list(range(n))
    counter = [0]
    bin_search(A, n, 0, n - 1, counter)
    binary_search_results.append((n, counter[0]))

print("n | log2(n) + 1 | Your call count")
print("--|-------------|----------------")
for n, count in binary_search_results:
    print(f"{n:,} | {n.bit_length()} | {count}")
""")
md("""
### 3.1 Results

| n | 16 | 1,024 | 1,048,576 |
|---|---:|---:|---:|
| `log₂ n + 1` | 5 | 11 | 21 |
| Your call count | 6 | 12 | 22 |

### 3.2
The final call is made after the remaining search interval has become empty. It increments the counter first, then `low > high` is true and it returns `-1`. That unsuccessful base-case call accounts for the extra one.

### 3.3
The list grows from 1,024 to 1,048,576 by a factor of 1,024 = `2¹⁰`, but the call count grows only from 12 to 22: 10 additional calls. This fits **Θ(log n)**, since multiplying the input by a power of two adds only a constant number of levels.
""")

md("""
## Part 4 — Three tree shapes: check the Master Theorem
""")
code("""
def top_heavy(n, work):  # T(n) = T(n/2) + n
    if n <= 1:
        return
    for _ in range(n):
        work[0] += 1
    top_heavy(n // 2, work)


def balanced(n, work):  # T(n) = 2T(n/2) + n
    if n <= 1:
        return
    for _ in range(n):
        work[0] += 1
    balanced(n // 2, work)
    balanced(n // 2, work)


def bottom_heavy(n, work):  # T(n) = 4T(n/2) + n
    if n <= 1:
        return
    for _ in range(n):
        work[0] += 1
    for _ in range(4):
        bottom_heavy(n // 2, work)
""")
md("""
### 4.1 Predictions (before running)

| Function | a, b, d | Master Theorem case and predicted Θ |
|---|---|---|
| `top_heavy` | a = 1, b = 2, d = 1 | Case 3; **Θ(n)** |
| `balanced` | a = 2, b = 2, d = 1 | Case 2; **Θ(n log n)** |
| `bottom_heavy` | a = 4, b = 2, d = 1 | Case 1; **Θ(n²)** |
""")
code("""
functions = [top_heavy, balanced, bottom_heavy]
master_results = []

for n in [256, 512, 1024, 2048]:
    row = []
    for function in functions:
        work = [0]
        function(n, work)
        row.append(work[0])
    master_results.append((n, *row))

print("n | top_heavy | balanced | bottom_heavy")
print("--|-----------|----------|-------------")
for row in master_results:
    print(f"{row[0]:,} | {row[1]:,} | {row[2]:,} | {row[3]:,}")

print("\\nRatios compared with previous row")
for index in range(1, len(master_results)):
    previous, current = master_results[index - 1], master_results[index]
    print(f"n={current[0]:,}: top={current[1]/previous[1]:.6f}, "
          f"balanced={current[2]/previous[2]:.6f}, bottom={current[3]/previous[3]:.6f}")
""")
md("""
### 4.2 Results

| n | top_heavy | Ratio | balanced | Ratio | bottom_heavy | Ratio |
|---:|---:|---:|---:|---:|---:|---:|
| 256 | 510 | — | 2,048 | — | 65,280 | — |
| 512 | 1,022 | 2.003922 | 4,608 | 2.250000 | 261,632 | 4.007843 |
| 1,024 | 2,046 | 2.001957 | 10,240 | 2.222222 | 1,047,552 | 4.003914 |
| 2,048 | 4,094 | 2.000978 | 22,528 | 2.200000 | 4,192,256 | 4.001955 |

### 4.3
The balanced counts exactly equal `n × log₂ n`: 2,048; 4,608; 10,240; and 22,528. `top_heavy` has a top-heavy tree: the root does the most work and each lower level does less. `balanced` has equal work at every level. `bottom_heavy` is bottom-heavy: the number of subproblems grows so fast that lower levels dominate the work.

### 4.4
The ratios settle near 2 for `top_heavy`, a little above 2 for `balanced`, and 4 for `bottom_heavy`. These correspond respectively to Master Theorem Case 3, Case 2, and Case 1. `bottom_heavy` grows much faster because each call creates four half-size calls; each lower level has twice as much total work as the level above it, leading to Θ(n²).
""")

md("""
## Part 5 — Naive Fibonacci versus a loop
""")
code("""
def fib(n, counter):
    counter[0] += 1
    if n <= 1:
        return n
    return fib(n - 1, counter) + fib(n - 2, counter)


def fib_loop(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


fibonacci_results = []
for n in [10, 20, 25, 30]:
    counter = [0]
    value = fib(n, counter)
    fibonacci_results.append((n, value, fib_loop(n), counter[0]))
    print(n, value, fib_loop(n), counter[0])
""")
md("""
### Fibonacci results

| n | 10 | 20 | 25 | 30 |
|---|---:|---:|---:|---:|
| `fib(n)` value | 55 | 6,765 | 75,025 | 832,040 |
| Calls to `fib` | 177 | 21,891 | 242,785 | 2,692,537 |
| Additions in `fib_loop` | 10 | 20 | 25 | 30 |
""")
code("""
def time_it(function, repeats=3):
    # Return the fastest of several elapsed-time measurements in seconds.
    measurements = []
    for _ in range(repeats):
        start = time.perf_counter()
        function()
        measurements.append(time.perf_counter() - start)
    return min(measurements)


fib_30_time = time_it(lambda: fib(30, [0]))
loop_30_time = time_it(lambda: fib_loop(30))
print(f"fib(30, [0]): {fib_30_time:.8f} s")
print(f"fib_loop(30): {loop_30_time:.8f} s")
""")
md("""
### 5.1 Timing
The cell above records the fastest of three local runs. Times depend on the computer and current workload, so enter the two values printed when the notebook is run in your own environment.
""")
code("""
ns = list(range(1, 31))
counts = []
for n in ns:
    counter = [0]
    fib(n, counter)
    counts.append(counter[0])

from pathlib import Path

Path("lab03").mkdir(exist_ok=True)
chart_path = "lab03/fib_calls.png"
plt.figure(figsize=(8, 5))
plt.plot(ns, counts, marker="o")
plt.yscale("log")
plt.xlabel("n")
plt.ylabel("Calls to fib (log scale)")
plt.title("Naive Fibonacci: lab03")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(chart_path, dpi=150)
plt.show()
print("Saved chart to", chart_path)

ratio_30_25 = counts[29] / counts[24]
print(f"calls(30) / calls(25) = {ratio_30_25:.6f}")
""")
md("""
### 5.3
`calls(30) / calls(25) = 2,692,537 / 242,785 ≈ 11.089`. In only five more input positions, the call count becomes about eleven times larger. This near-constant multiplicative growth is why the graph appears nearly straight on a logarithmic y-axis and shows exponential growth.

### 5.4
`fib_loop` is much faster because it performs only one pass and keeps the previous two Fibonacci values, using Θ(n) additions and Θ(1) extra space. The naive recursive version repeatedly recomputes the same subproblems; for example, calls such as `fib(20)` occur many times inside larger calls. Its repeated work makes it exponential.
""")

md("""
## Part 6 — Brute force versus fast power
""")
code("""
def power_brute(a, n, m, counter):
    result = 1
    for _ in range(n):
        result = (result * a) % m
        counter[0] += 1
    return result


def power_fast(a, n, m, counter):
    if n == 0:
        return 1
    half = power_fast(a, n // 2, m, counter)
    result = (half * half) % m
    counter[0] += 1
    if n % 2 == 1:
        result = (result * a) % m
        counter[0] += 1
    return result


M = 1_000_000_007
power_results = []
for n in [10, 100, 1000, 1_000_000]:
    c1, c2 = [0], [0]
    r1 = power_brute(3, n, M, c1)
    r2 = power_fast(3, n, M, c2)
    power_results.append((n, r1 == r2, c1[0], c2[0]))
    print(n, r1 == r2, c1[0], c2[0])
""")
md("""
### 6.1 Results

| n | 10 | 100 | 1,000 | 1,000,000 |
|---|---:|---:|---:|---:|
| Same answer? | True | True | True | True |
| `power_brute` multiplications | 10 | 100 | 1,000 | 1,000,000 |
| `power_fast` multiplications | 6 | 10 | 16 | 27 |

### 6.2
`power_fast` follows `T(n) = T(⌊n / 2⌋) + O(1)`, so it is **Θ(log n)**. There is one squaring multiplication for every nonzero recursion level. There is also an extra multiplication whenever the current exponent is odd, which corresponds to a `1` bit in the binary representation of `n`. For 1,000,000, there are 20 recursion levels and 7 odd-exponent steps, giving 27 multiplications.
""")

md("""
## Part 7 — AI code review: a hidden cost in recursion
""")
code("""
def total_ai(A):
    if not A:
        return 0
    return A[0] + total_ai(A[1:])


print("total_ai([3, 1, 4]) =", total_ai([3, 1, 4]))
try:
    print("total_ai(range(2000)) =", total_ai(list(range(2000))))
except RecursionError as error:
    print("total_ai(range(2000)) error:", type(error).__name__, "-", error)
""")
md("""
### 7.1
For a 2,000-item list, `total_ai` normally raises `RecursionError` because it makes one recursive call per item, exceeding Python's recursion-depth limit. It also creates many unnecessary list copies before reaching that limit.

### 7.2
Slicing `A[1:]` copies `n - 1` elements at a call on a list of length `n`, so the recurrence is `T(n) = T(n - 1) + Θ(n)` with `T(0) = Θ(1)`. The sum of the copying costs is `n + (n - 1) + ... + 1`, so the running time is **Θ(n²)**. It also uses Θ(n²) total copied-element work across the whole recursion.
""")
code("""
def total_recursive(A, n=None):
    # Recursively total A without creating slices.
    if n is None:
        n = len(A)
    if n == 0:
        return 0
    return A[n - 1] + total_recursive(A, n - 1)


def total_loop(A):
    # Total A iteratively, avoiding recursion depth and slice copies.
    result = 0
    for value in A:
        result += value
    return result


sample = [3, 1, 4]
print("total_recursive([3, 1, 4]) =", total_recursive(sample))
print("total_loop([3, 1, 4]) =", total_loop(sample))
print("total_loop(range(2000)) =", total_loop(list(range(2000))))
""")
md("""
The repaired recursive version uses an index (`n`) instead of a slice, so it has Θ(n) work but is still limited by Python's recursion depth. The loop version also has Θ(n) work and works for 2,000 items because it does not use recursive stack frames.
""")

md("""
## Reflection

### 1. How does counting calls help you check a recurrence?
Counting calls turns the recurrence into observable data. After measuring several input sizes, I can compare the change in calls with the recurrence's predicted pattern, such as adding one call per level for linear recursion or adding one level when the input doubles for binary search. If the measured counts disagree, the code or the recurrence probably missed a base-case or recursive call.

### 2. Would the short Fibonacci and total functions have seemed slow? What will you check next time?
Before this lab, the short functions could look efficient because they are easy to read. The measurements show that short code can hide repeated subproblems, deep call stacks, and costly operations such as list slicing. Next time I will identify the base case and number of subcalls, check whether arguments are copied, estimate the recurrence, and test call counts at increasing input sizes.
""")

nb["cells"] = cells
nb["metadata"] = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.12"},
}

notebook_path = lab_dir / "lab03_surname.ipynb"
nbf.write(nb, notebook_path)

readme = """# Lab 03: Recursion Lab

This lab explored recursive functions, recursion depth, call counting, recurrences, and the Master Theorem. The measured factorial and binary-search call counts matched the predicted linear and logarithmic patterns from the lecture. The balanced recursion tree produced exactly `n log2(n)` units of work for the tested powers of two. A surprising result was that naive Fibonacci required 2,692,537 calls at `n = 30`, even though the equivalent loop uses only 30 additions. The final section also showed that recursive list slicing can add a hidden quadratic copying cost.
"""
(lab_dir / "README.md").write_text(readme, encoding="utf-8")
print(f"Created {notebook_path}")
print(f"Created {lab_dir / 'README.md'}")