# Python `iter()` and `next()`

_A complete beginner-to-advanced guide with real-world analogies and practical examples_

If you truly understand **`iter()`** and **`next()`**, you'll understand how **`for` loops**, **`enumerate()`**, **generators**, and many Python libraries work internally.

---

# The Big Picture

Imagine you have a playlist.

```
Song 1
Song 2
Song 3
Song 4
```

There are two ways to play it.

### Method 1

Press **Next** manually.

```
Next
Next
Next
```

### Method 2

Press **Auto Play**.

Python works exactly the same way.

- `next()` = Press **Next**
- `for` loop = **Auto Play**

---

# What is an Iterator?

An **iterator** is an object that remembers:

- where you currently are
- what the next item is

Think of it like a bookmark in a book.

```
Book

Page 1
Page 2
Page 3
Page 4

Bookmark →
```

Every time you call `next()`, the bookmark moves forward.

---

# What is `iter()`?

`iter()` converts an **iterable** into an **iterator**.

Example

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(iterator)
```

Output

```text
<list_iterator object at ...>
```

Notice

It doesn't return the first number.

It returns an **iterator object**.

---

# What is an Iterable?

An iterable is anything you can loop over.

Examples

```python
list
tuple
string
dictionary
set
range
```

Examples

```python
[1,2,3]

(1,2,3)

"Python"

{"a":1}

range(10)
```

These are **iterables**.

They are **not** iterators.

---

# Iterable vs Iterator

| Iterable                  | Iterator                                |
| ------------------------- | --------------------------------------- |
| Collection of items       | Object that produces one item at a time |
| Can create many iterators | Keeps track of current position         |
| Example: list             | Example: list_iterator                  |

Think of it this way.

A **Netflix series** is iterable.

The **video player** is the iterator.

You can restart the series by opening a new player.

---

# Using `next()`

```python
numbers = [10,20,30]

it = iter(numbers)

print(next(it))
```

Output

```text
10
```

Again

```python
print(next(it))
```

Output

```text
20
```

Again

```python
print(next(it))
```

Output

```text
30
```

Again

```python
print(next(it))
```

Output

```text
StopIteration
```

Nothing is left.

---

# Visual Representation

```
numbers

[10,20,30]
   ↑
```

After first `next()`

```
10 returned

[10,20,30]
      ↑
```

After second

```
20 returned

[10,20,30]
          ↑
```

After third

```
30 returned

Finished
```

---

# Why StopIteration?

Python needs a way to know

"There are no more items."

So it raises

```text
StopIteration
```

---

# Handling StopIteration

```python
numbers = [10,20]

it = iter(numbers)

while True:
    try:
        print(next(it))
    except StopIteration:
        break
```

Output

```text
10
20
```

---

# How a `for` Loop Works Internally

When you write

```python
numbers = [10,20,30]

for number in numbers:
    print(number)
```

Python secretly does something very similar to this:

```python
iterator = iter(numbers)

while True:
    try:
        number = next(iterator)
        print(number)
    except StopIteration:
        break
```

This is one of the most important things to understand in Python.

A `for` loop is just a convenient wrapper around `iter()` and `next()`.

---

# Strings

```python
word = "CAT"

it = iter(word)

print(next(it))
print(next(it))
print(next(it))
```

Output

```text
C
A
T
```

---

# Tuples

```python
colors = ("Red","Green","Blue")

it = iter(colors)

print(next(it))
```

Output

```text
Red
```

---

# Dictionaries

```python
student = {
    "name":"Ali",
    "age":20
}

it = iter(student)

print(next(it))
```

Output

```text
name
```

Remember

Dictionary iterator returns **keys**.

---

# Real World Example

Imagine a queue at a bank.

```
Ali
Sara
Ahmed
Hamza
```

Customer service representative says

```
Next please.
```

Python

```python
queue = ["Ali","Sara","Ahmed"]

it = iter(queue)

print(next(it))
```

Output

```text
Ali
```

Again

```python
print(next(it))
```

Output

```text
Sara
```

Exactly like a bank token system.

---

# Why not use indexing?

Instead of

```python
numbers = [10,20,30]

print(numbers[0])
print(numbers[1])
print(numbers[2])
```

Iterator automatically remembers the position.

```python
it = iter(numbers)

next(it)

next(it)

next(it)
```

No index variable needed.

---

# Default Value with `next()`

Normally

```python
next(it)
```

raises

```text
StopIteration
```

Instead

```python
next(it, "Finished")
```

Example

```python
numbers = [1]

it = iter(numbers)

print(next(it))
print(next(it, "Done"))
```

Output

```text
1
Done
```

This avoids handling an exception.

---

# Using `iter()` with Files

Suppose a file contains:

```text
Ali
Sara
Ahmed
```

```python
with open("students.txt") as file:
    it = iter(file)

    print(next(it))
```

Output

```text
Ali
```

Files are iterators, so they can be read one line at a time without loading the whole file into memory.

---

# Machine Learning Example

Imagine you have millions of images.

```
Image1
Image2
Image3
...
```

Loading everything into RAM would be expensive.

Instead, an iterator provides one image at a time.

```python
dataset_iterator = iter(dataset)

image = next(dataset_iterator)
```

Frameworks like **PyTorch** and **TensorFlow** use this idea extensively in data loaders.

---

# Relationship with `enumerate()`

Remember

```python
for index, value in enumerate(numbers):
    ...
```

Internally

- `enumerate()` creates an iterator.
- Each call to `next()` returns:

```python
(index, value)
```

Example

```python
numbers = [10,20]

e = enumerate(numbers)

print(next(e))
print(next(e))
```

Output

```text
(0,10)
(1,20)
```

---

# Common Interview Questions

### Is every iterable an iterator?

❌ No.

A list is iterable, but not an iterator.

```python
numbers = [1,2,3]

next(numbers)
```

Error

```text
TypeError
```

You must first create an iterator:

```python
it = iter(numbers)

next(it)
```

---

### Can an iterator be reused?

Usually **no**. Once an iterator is exhausted, it stays exhausted.

```python
numbers = [1,2]

it = iter(numbers)

print(next(it))
print(next(it))

# Exhausted
```

To iterate again:

```python
it = iter(numbers)
```

This creates a **new iterator** starting from the beginning.

---

### Why are iterators useful?

- Save memory by producing values one at a time (lazy evaluation)
- Useful for very large datasets
- Foundation of generators, file reading, and streaming data
- Power many Python libraries under the hood

---

# Cheat Sheet

| Function            | Purpose                                             |
| ------------------- | --------------------------------------------------- |
| `iter(obj)`         | Convert an iterable into an iterator                |
| `next(it)`          | Get the next item from an iterator                  |
| `next(it, default)` | Return `default` instead of raising `StopIteration` |
| `StopIteration`     | Raised when no items remain                         |

---

# Summary Diagram

```
List
│
│  iter()
▼
Iterator
│
├── next() → First item
├── next() → Second item
├── next() → Third item
└── next() → StopIteration
```

## Key Takeaways

- An **iterable** is a collection you can loop over (list, tuple, string, dictionary, etc.).
- `iter()` creates an **iterator**, which remembers the current position.
- `next()` retrieves one item at a time from an iterator.
- A `for` loop internally uses `iter()` and repeatedly calls `next()` until `StopIteration` is raised.
- Iterators are memory-efficient because they produce values on demand, making them ideal for large datasets, files, generators, and streaming applications.
