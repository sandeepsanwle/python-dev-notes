# 🏆 Competitive Programming

> Master data structures & algorithms for contests and interviews.

## 🎯 Overview

Competitive programming sharpens problem-solving with data structures and algorithms (DSA) under time constraints. The same skills power coding interviews at top companies.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python Basics] --> B[Time/Space Complexity]
    B --> C[Arrays & Strings]
    C --> D[Hashing & Two Pointers]
    D --> E[Stacks, Queues, Linked Lists]
    E --> F[Recursion & Backtracking]
    F --> G[Trees & Graphs]
    G --> H[Dynamic Programming]
    H --> I[Greedy & Advanced Topics]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | Big-O, arrays, strings, hashing, sorting/searching |
| Intermediate | Linked lists, stacks/queues, trees, recursion, two pointers |
| Advanced | Graphs (BFS/DFS), DP, greedy, tries, segment trees |

## 🧠 Required Skills

- Python fluency & built-ins
- Big-O analysis
- Core data structures & algorithms
- Pattern recognition

## 📚 Topic Notes

### Time & Space Complexity (Big-O)
Measure how runtime/memory grow with input size. Know common classes: O(1), O(log n), O(n), O(n log n), O(n²), O(2ⁿ).

### Essential Python for CP
- `collections`: `deque`, `defaultdict`, `Counter`.
- `heapq`: priority queue / min-heap.
- `bisect`: binary search on sorted lists.
- `functools.lru_cache`: memoization.
- `math`, `itertools` for combinatorics.

```python
from collections import deque, Counter
import heapq, bisect
```

### Core Patterns
| Pattern | Use For |
| --- | --- |
| Two Pointers | sorted arrays, pairs |
| Sliding Window | subarrays/substrings |
| Hashing | lookups, frequency |
| BFS/DFS | trees & graphs traversal |
| Binary Search | sorted search / answer space |
| Dynamic Programming | overlapping subproblems |
| Greedy | local-optimal choices |
| Backtracking | combinations/permutations |

### Data Structures
Arrays, strings, hash maps/sets, stacks, queues, linked lists, trees (BST, heaps), graphs, tries, union-find.

### Dynamic Programming
Break problems into overlapping subproblems; memoize (top-down) or tabulate (bottom-up). Classics: knapsack, LIS, edit distance, coin change.

## 🛠️ Practice Plan

- Solve 1–2 problems daily on LeetCode/Codeforces/HackerRank.
- Master one pattern at a time.
- Time yourself; review editorial solutions.
- Re-solve missed problems after a week.

## 🎤 Interview Topics

- Complexity analysis
- DS operations & trade-offs
- Common patterns (above)
- Recursion vs iteration
- Optimizing brute force → optimal

➡️ See [python-interview-questions.md](../07-interview-preparation/python-interview-questions.md)

## 📦 Useful Modules

`collections`, `heapq`, `bisect`, `itertools`, `functools`, `math`, `sys` (fast I/O).

## ✅ Best Practices

- Read constraints to infer the expected complexity.
- Start with brute force, then optimize.
- Use the right data structure for the operation.
- Handle edge cases (empty, duplicates, overflow).
- Practice consistently and review patterns.

---

[⬅️ Back to main README](../README.md)
