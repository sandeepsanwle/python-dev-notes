# 🔢 NumPy Cheat Sheet

```python
import numpy as np
```

## Create Arrays
```python
np.array([1, 2, 3])
np.zeros((2, 3)); np.ones((2, 3))
np.full((2, 2), 7); np.eye(3)
np.arange(0, 10, 2)            # [0 2 4 6 8]
np.linspace(0, 1, 5)          # 5 evenly spaced
np.random.rand(2, 3)          # uniform [0,1)
np.random.randn(3)            # normal
np.random.randint(0, 10, 5)
```

## Inspect
```python
a.shape; a.ndim; a.size; a.dtype
a.reshape(3, 2); a.flatten(); a.T
```

## Indexing & Slicing
```python
a[0]; a[-1]; a[1:4]
a[a > 5]                      # boolean mask
a[:, 0]                       # first column
a[1, 2]                       # row 1, col 2
```

## Math (vectorized)
```python
a + b; a * 2; a ** 2
np.sqrt(a); np.exp(a); np.log(a)
a.sum(); a.mean(); a.std(); a.min(); a.max()
a.sum(axis=0)                 # column sums
np.dot(a, b); a @ b           # matrix mult
```

## Useful
```python
np.concatenate([a, b])
np.stack([a, b]); np.vstack; np.hstack
np.where(a > 0, 1, -1)        # conditional
np.unique(a)
np.sort(a); np.argsort(a)
np.clip(a, 0, 10)
```

## Broadcasting
```python
a = np.array([[1], [2], [3]])  # (3,1)
b = np.array([10, 20, 30])     # (3,)
a + b                          # -> (3,3)
```

---

[⬅️ Back to Cheat Sheets](./README.md)
