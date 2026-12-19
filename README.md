# Lab 03: Recursion Lab

This lab explored recursive functions, recursion depth, call counting, recurrences, and the Master Theorem. The measured factorial and binary-search call counts matched the predicted linear and logarithmic patterns from the lecture. The balanced recursion tree produced exactly `n log2(n)` units of work for the tested powers of two. A surprising result was that naive Fibonacci required 2,692,537 calls at `n = 30`, even though the equivalent loop uses only 30 additions. The final section also showed that recursive list slicing can add a hidden quadratic copying cost.
