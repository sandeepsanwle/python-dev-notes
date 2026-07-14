# Python Collections Cheat Sheet 🐍

> A quick revision guide for Python Lists, Tuples, Sets, and Dictionaries.

---

# 1. List []

## Definition
A **List** is an ordered collection of items that **can be changed** (mutable) and allows duplicate values.

```python
fruits = ["Apple", "Banana", "Mango"]
```

### Easy Memory Tip 🧠
Think of a **Shopping Cart** 🛒

- You can add items.
- You can remove items.
- You can rearrange items.
- Duplicate items are allowed.

**Remember:**
> **List = Flexible Collection**

---

## Common Use Cases

- Shopping Cart
- Student Marks
- To-Do List
- Playlist
- API Response Data

---

## Top Methods

| Method | What it does | Example |
|---------|--------------|---------|
| `append()` | Add item at end | `list.append("Apple")` |
| `remove()` | Remove item by value | `list.remove("Apple")` |
| `pop()` | Remove item by index | `list.pop()` |
| `sort()` | Sort the list | `list.sort()` |
| `count()` | Count occurrences | `list.count("Apple")` |

---

# 2. Tuple ()

## Definition

A **Tuple** is an ordered collection whose values **cannot be changed** after creation (immutable).

```python
student = ("Rahul", 20, "Indore")
```

### Easy Memory Tip 🧠

Think of an **Aadhaar Number** 🪪

Once issued, it should not change.

**Remember:**
> **Tuple = Fixed Data**

---

## Common Use Cases

- GPS Coordinates
- RGB Colors
- Database Records
- Employee IDs
- Configuration Values

---

## Common Methods / Operations

| Method | What it does | Example |
|---------|--------------|---------|
| `count()` | Count values | `t.count(10)` |
| `index()` | Find position | `t.index(20)` |
| `len()` | Total items | `len(t)` |
| `in` | Check existence | `"Rahul" in t` |
| Slicing | Get part of tuple | `t[1:3]` |

---

# 3. Set {}

## Definition

A **Set** stores only **unique values**.

Duplicate values are automatically removed.

```python
students = {"Rahul", "Aman", "Rahul"}

print(students)
```

Output

```
{'Rahul', 'Aman'}
```

### Easy Memory Tip 🧠

Think of an **Attendance Register** 📋

A student's name can appear only once.

**Remember:**
> **Set = Unique Values Only**

---

## Common Use Cases

- Remove duplicates
- Unique Visitors
- Tags
- Permissions
- Comparing Data

---

## Top Methods

| Method | What it does | Example |
|---------|--------------|---------|
| `add()` | Add value | `set.add(10)` |
| `remove()` | Remove value | `set.remove(10)` |
| `union()` | Combine sets | `A.union(B)` |
| `intersection()` | Common values | `A.intersection(B)` |
| `difference()` | Values in first set only | `A.difference(B)` |

---

# 4. Dictionary {}

## Definition

A **Dictionary** stores data in **Key : Value** pairs.

```python
student = {
    "name": "Rahul",
    "age": 20
}
```

### Easy Memory Tip 🧠

Think of a **Student ID Card** 🎓

Every field has a label (key).

```
Name  -> Rahul
Age   -> 20
City  -> Indore
```

**Remember:**
> **Dictionary = Key → Value**

---

## Common Use Cases

- User Profile
- JSON Data
- API Responses
- Configuration Files
- Product Details

---

## Top Methods

| Method | What it does | Example |
|---------|--------------|---------|
| `get()` | Get value safely | `dict.get("name")` |
| `keys()` | Get all keys | `dict.keys()` |
| `values()` | Get all values | `dict.values()` |
| `items()` | Get key-value pairs | `dict.items()` |
| `update()` | Update dictionary | `dict.update({...})` |

---

# Quick Comparison

| Feature | List | Tuple | Set | Dictionary |
|----------|------|-------|-----|------------|
| Ordered | ✅ Yes | ✅ Yes | ❌ No | ✅ Yes (Python 3.7+) |
| Mutable | ✅ Yes | ❌ No | ✅ Yes | ✅ Yes |
| Duplicate Values | ✅ Yes | ✅ Yes | ❌ No | Keys ❌, Values ✅ |
| Indexing | ✅ Yes | ✅ Yes | ❌ No | By Key |
| Syntax | `[]` | `()` | `{}` | `{key:value}` |

---

# How to Choose?

| If you want... | Use |
|----------------|-----|
| Change data later | ✅ List |
| Store fixed data | ✅ Tuple |
| Remove duplicates | ✅ Set |
| Store key-value data | ✅ Dictionary |

---

# Easy Trick to Remember

| Collection | Think Of | Keyword |
|------------|----------|---------|
| **List** | Shopping Cart 🛒 | Flexible |
| **Tuple** | Aadhaar Number 🪪 | Fixed |
| **Set** | Attendance Register 📋 | Unique |
| **Dictionary** | Student ID Card 🎓 | Key → Value |

---

# Interview One-Liners

### List
> An ordered, mutable collection that allows duplicate values.

### Tuple
> An ordered, immutable collection that allows duplicate values.

### Set
> An unordered collection that stores only unique values.

### Dictionary
> A mutable collection that stores data as key-value pairs.

---

## Pro Tip 💡

Whenever you learn a new method, ask yourself these three questions:

1. **What does it do?**
2. **When would I use it in a real project?**
3. **Can I write a small example from memory?**

If you can answer all three without looking at notes, you've truly learned the concept.
