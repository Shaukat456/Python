# Python Output MCQs

### 1. List Indexing

```python
lst = [10, 20, 30, 40]
print(lst[2])
```

**A.** 20
**B.** 30
**C.** 40
**D.** Error

---

### 2. List Modification

```python
lst = [1, 2, 3]
lst.append(4)
print(lst)
```

**A.** [1, 2, 3]
**B.** [4, 1, 2, 3]
**C.** [1, 2, 3, 4]
**D.** Error

---

### 3. List Slicing

```python
lst = [1, 2, 3, 4, 5]
print(lst[1:4])
```

**A.** [1, 2, 3]
**B.** [2, 3, 4]
**C.** [2, 3, 4, 5]
**D.** [1, 2, 3, 4]

---

### 4. Tuple Access

```python
t = (5, 10, 15)
print(t[-1])
```

**A.** 5
**B.** 10
**C.** 15
**D.** Error

---

### 5. Tuple Length

```python
t = (1, 2, 3, 4)
print(len(t))
```

**A.** 3
**B.** 4
**C.** 5
**D.** Error

---

### 6. Dictionary Value

```python
d = {"a": 10, "b": 20}
print(d["b"])
```

**A.** a
**B.** 10
**C.** 20
**D.** Error

---

### 7. Dictionary Keys

```python
d = {"x": 1, "y": 2}
print(len(d))
```

**A.** 1
**B.** 2
**C.** 3
**D.** Error

---

### 8. Dictionary Update

```python
d = {"a": 1}
d["b"] = 2
print(d)
```

**A.** {'a': 1}
**B.** {'b': 2}
**C.** {'a': 1, 'b': 2}
**D.** Error

---

### 9. For Loop

```python
for i in range(3):
    print(i, end=" ")
```

**A.** 1 2 3
**B.** 0 1 2
**C.** 0 1 2 3
**D.** 3

---

### 10. For Loop Sum

```python
s = 0
for i in range(1, 4):
    s += i
print(s)
```

**A.** 3
**B.** 6
**C.** 10
**D.** 4

---

### 11. For Loop with List

```python
lst = [2, 4, 6]
for x in lst:
    print(x//2, end=" ")
```

**A.** 1 2 3
**B.** 2 4 6
**C.** 1 2
**D.** Error

---

### 12. While Loop

```python
i = 1
while i < 4:
    print(i, end=" ")
    i += 1
```

**A.** 1 2 3
**B.** 0 1 2 3
**C.** 1 2 3 4
**D.** Infinite Loop

---

### 13. While Loop Sum

```python
i = 1
s = 0
while i <= 3:
    s += i
    i += 1
print(s)
```

**A.** 3
**B.** 5
**C.** 6
**D.** 7

---

### 14. Nested Loop

```python
for i in range(2):
    for j in range(2):
        print(i+j, end=" ")
```

**A.** 0 1 1 2
**B.** 1 2 3 4
**C.** 0 1 2
**D.** Error

---

### 15. List and For Loop

```python
lst = [1, 2, 3]
for i in range(len(lst)):
    print(lst[i]*2, end=" ")
```

**A.** 1 2 3
**B.** 2 4 6
**C.** 3 6 9
**D.** Error

---

### 16. Tuple in Loop

```python
t = (2, 4, 6)
s = 0
for x in t:
    s += x
print(s)
```

**A.** 6
**B.** 10
**C.** 12
**D.** 14

---

### 17. Dictionary Iteration

```python
d = {"a": 1, "b": 2}
for k in d:
    print(k, end=" ")
```

**A.** 1 2
**B.** a b
**C.** a 1 b 2
**D.** Error

---

### 18. List Pop

```python
lst = [10, 20, 30]
lst.pop()
print(lst)
```

**A.** [10, 20]
**B.** [20, 30]
**C.** [10, 20, 30]
**D.** Error

---

### 19. While Loop Countdown

```python
n = 3
while n > 0:
    print(n, end=" ")
    n -= 1
```

**A.** 1 2 3
**B.** 3 2 1
**C.** 3 2
**D.** Infinite Loop

---

### 20. List + Dictionary

```python
lst = [1, 2]
d = {"x": 10}

print(lst[1] + d["x"])
```

**A.** 10
**B.** 11
**C.** 12
**D.** Error

---

## 21. List Concatenation

```python
a = [1, 2]
b = [3, 4]
print(a + b)
```

**A.** [1, 2, 3, 4]
**B.** [4, 6]
**C.** [[1, 2], [3, 4]]
**D.** Error

---

## 22. Tuple Multiplication

```python
t = (1, 2)
print(t * 2)
```

**A.** (1, 2, 1, 2)
**B.** (2, 4)
**C.** (1, 2, 2)
**D.** Error

---

## 23. Dictionary Length

```python
d = {"a": 1, "b": 2, "c": 3}
print(len(d))
```

**A.** 2
**B.** 3
**C.** 4
**D.** Error

---

## 24. For Loop with Range

```python
for i in range(2, 6):
    print(i, end=" ")
```

**A.** 2 3 4 5
**B.** 2 3 4 5 6
**C.** 1 2 3 4 5
**D.** 3 4 5 6

---

## 25. While Loop

```python
i = 5
while i > 2:
    print(i, end=" ")
    i -= 1
```

**A.** 5 4 3
**B.** 5 4 3 2
**C.** 4 3 2
**D.** Infinite Loop

---

## 26. List Index

```python
lst = [5, 10, 15]
print(lst[-2])
```

**A.** 5
**B.** 10
**C.** 15
**D.** Error

---

## 27. Dictionary Update Existing Key

```python
d = {"x": 5}
d["x"] = 10
print(d["x"])
```

**A.** 5
**B.** 10
**C.** x
**D.** Error

---

## 28. For Loop with Step

```python
for i in range(1, 8, 2):
    print(i, end=" ")
```

**A.** 1 3 5 7
**B.** 1 2 3 4 5 6 7
**C.** 1 3 5
**D.** 2 4 6

---

## 29. List Inside Loop

```python
lst = [1, 3, 5]
s = 0

for x in lst:
    s += x

print(s)
```

**A.** 8
**B.** 9
**C.** 15
**D.** Error

---

## 30. Dictionary Access in Loop

```python
d = {"a": 2, "b": 3}
s = 0

for k in d:
    s += d[k]

print(s)
```

**A.** 2
**B.** 3
**C.** 5
**D.** Error

---
