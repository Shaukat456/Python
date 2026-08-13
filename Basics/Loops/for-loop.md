# Python `for` Loop — From Beginner to Real-World Usage

If you understand `while`, then `for` becomes much easier.


For example, if you have:

```python
students = ["Ali", "Ahmed", "Sara"]
```

You can say:

```python
for student in students:
    print(student)
```

Python will take:

```text
Ali
↓
Ahmed
↓
Sara
```

one by one.

---

# 1. Why do we need `for` loops?

Suppose:

```python
numbers = [10, 20, 30, 40, 50]
```

Without a loop:

```python
print(numbers[0])
print(numbers[1])
print(numbers[2])
print(numbers[3])
print(numbers[4])
```

That's repetitive.

With `for`:

```python
for number in numbers:
    print(number)
```

Much cleaner.

---

# 2. Basic syntax

```python
for variable in iterable:
    # code
```

For example:

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

Output:

```text
10
20
30
```

Let's break it down:

```python
for number in numbers:
```

means:

> "Take each item from `numbers`, one at a time, and temporarily put it inside `number`."

So internally, conceptually:

```text
number = 10 → print
number = 20 → print
number = 30 → print
```

---

# 3. What is an "iterable"?

This is an important Python concept.

An **iterable** is basically something that Python can go through **one item at a time**.

Common iterables:

```python
list
tuple
string
dictionary
set
range
```

For example:

### List

```python
for x in [1, 2, 3]:
    print(x)
```

### Tuple

```python
for x in (10, 20, 30):
    print(x)
```

### String

```python
for character in "Python":
    print(character)
```

Output:

```text
P
y
t
h
o
n
```

### Range

```python
for x in range(5):
    print(x)
```

Output:

```text
0
1
2
3
4
```

---

# 4. `for` loop with a list

This is probably the most common use.

```python
fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(fruit)
```

Output:

```text
apple
banana
mango
```

Notice that we don't need indexes.

Instead of:

```python
fruits[0]
fruits[1]
fruits[2]
```

we simply say:

```python
for fruit in fruits:
```

This is one of the major strengths of Python.

---

# 5. What is happening behind the scenes?

When you write:

```python
for fruit in fruits:
    print(fruit)
```

conceptually Python does something like:

```text
Get first item
     ↓
Put it in fruit
     ↓
Run body
     ↓
Get next item
     ↓
Put it in fruit
     ↓
Run body
     ↓
...
     ↓
No more items
     ↓
Stop
```

This is why `for` is so useful for collections.

---

# 6. `for` with `range()`

This is extremely important.

You will see:

```python
range()
```

everywhere in Python.

### Basic

```python
for i in range(5):
    print(i)
```

Output:

```text
0
1
2
3
4
```

Notice:

> `range(5)` stops **before** 5.

So:

```python
range(5)
```

means:

```text
0, 1, 2, 3, 4
```

---

# 7. Why does `range()` start from 0?

Because Python uses **zero-based indexing**.

For example:

```python
students = ["Ali", "Ahmed", "Sara"]
```

Their indexes are:

```text
Ali    → 0
Ahmed  → 1
Sara   → 2
```

Similarly:

```python
range(3)
```

produces:

```text
0
1
2
```

---

# 8. `range(start, stop)`

You can specify where to start.

```python
for i in range(2, 6):
    print(i)
```

Output:

```text
2
3
4
5
```

Again:

```text
start = included
stop  = excluded
```

So:

```python
range(2, 6)
```

means:

```text
2 ≤ i < 6
```

---

# 9. `range(start, stop, step)`

You can also specify the step.

```python
for i in range(0, 10, 2):
    print(i)
```

Output:

```text
0
2
4
6
8
```

Here:

```text
start = 0
stop  = 10
step  = 2
```

Think:

```text
0 → +2 → 2 → +2 → 4 → +2 → 6 → +2 → 8
```

---

# 10. Counting backwards

Use a negative step:

```python
for i in range(10, 0, -1):
    print(i)
```

Output:

```text
10
9
8
7
6
5
4
3
2
1
```

This is useful for:

* countdowns
* reverse processing
* indexes
* algorithms

---

# 11. `for` vs `while` using the same problem

Suppose you want to print 1–5.

### `for`

```python
for i in range(1, 6):
    print(i)
```

Very simple.

### `while`

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

Both work.

But `for` is cleaner because we already know:

> "I need to iterate from 1 to 5."

---

# 12. When should you use `for`?

Use `for` when you have something to iterate over.

For example:

```text
List
Tuple
String
Dictionary
Set
Range
File
Generator
```

or when you know the number/range of iterations.

Examples:

```python
for student in students:
```

```python
for character in text:
```

```python
for number in range(100):
```

---

# 13. Iterating over strings

A string is also iterable.

```python
word = "Python"

for character in word:
    print(character)
```

Output:

```text
P
y
t
h
o
n
```

This is useful for things like:

* character processing
* counting letters
* searching
* validation
* text processing

---

# 14. Example: count vowels

```python
text = "hello world"

count = 0

for character in text:

    if character in "aeiou":
        count += 1

print(count)
```

Output:

```text
3
```

Why?

The vowels are:

```text
e
o
o
```

---

# 15. Example: find a specific character

```python
text = "python programming"

for character in text:

    if character == "p":
        print("Found p")
```

---

# 16. `for` with dictionaries

Dictionaries behave slightly differently.

```python
student = {
    "name": "Ali",
    "age": 22,
    "grade": "A"
}
```

If you do:

```python
for item in student:
    print(item)
```

You get the **keys**:

```text
name
age
grade
```

---

# 17. Dictionary values

Use `.values()`:

```python
for value in student.values():
    print(value)
```

Output:

```text
Ali
22
A
```

---

# 18. Dictionary keys and values together

Use `.items()`:

```python
for key, value in student.items():
    print(key, value)
```

Output:

```text
name Ali
age 22
grade A
```

This pattern is extremely common in real Python programs.

---

# 19. `enumerate()` — very important

Suppose:

```python
students = ["Ali", "Ahmed", "Sara"]
```

You want both:

```text
index
+
value
```

You could do:

```python
for i in range(len(students)):
    print(i, students[i])
```

But Python provides a much cleaner solution:

```python
for index, student in enumerate(students):
    print(index, student)
```

Output:

```text
0 Ali
1 Ahmed
2 Sara
```

You can even start counting from 1:

```python
for index, student in enumerate(students, start=1):
    print(index, student)
```

Output:

```text
1 Ali
2 Ahmed
3 Sara
```

This is much better than manually managing an index.

---

# 20. `break` in a `for` loop

Just like `while`, `break` stops the loop.

```python
numbers = [10, 20, 30, 40, 50]

for number in numbers:

    if number == 30:
        break

    print(number)
```

Output:

```text
10
20
```

As soon as Python sees:

```python
number == 30
```

it executes:

```python
break
```

and leaves the loop.

---

# 21. `continue` in a `for` loop

`continue` skips the current iteration.

```python
for number in range(1, 6):

    if number == 3:
        continue

    print(number)
```

Output:

```text
1
2
4
5
```

When `number == 3`, Python skips:

```python
print(number)
```

and moves to the next iteration.

---

# 22. `for` + `else`

Python also allows:

```python
for item in collection:
    ...
else:
    ...
```

Example:

```python
numbers = [1, 2, 3]

for number in numbers:
    print(number)

else:
    print("Loop finished")
```

Output:

```text
1
2
3
Loop finished
```

But if you use `break`:

```python
for number in numbers:

    if number == 2:
        break

    print(number)

else:
    print("Loop finished")
```

The `else` doesn't run because the loop was stopped by `break`.

This is particularly useful for **searching**.

---

# 23. Searching with `for`

Suppose:

```python
numbers = [10, 20, 30, 40]
```

We want to find `30`.

```python
for number in numbers:

    if number == 30:
        print("Found!")
        break
```

This is a very common pattern:

```text
Search
 ↓
Found?
 ↓
YES → break
```

---

# 24. Nested `for` loops

A loop inside another loop is called a **nested loop**.

Example:

```python
for i in range(3):

    for j in range(3):

        print(i, j)
```

Output:

```text
0 0
0 1
0 2
1 0
1 1
1 2
2 0
2 1
2 2
```

Think of it like:

```text
i = 0
   j = 0
   j = 1
   j = 2

i = 1
   j = 0
   j = 1
   j = 2

i = 2
   j = 0
   j = 1
   j = 2
```

---

# 25. Real-world example: multiplication table

```python
number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
```

Output:

```text
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
...
5 x 10 = 50
```

---

# 26. Nested loops for matrices

Since you're also learning physics/math, this is important.

Suppose:

```python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
```

You can iterate through it:

```python
for row in matrix:

    for value in row:
        print(value)
```

Output:

```text
1
2
3
4
5
6
7
8
9
```

Conceptually:

```text
matrix
   ↓
row
 ┌─────────┐
 │ 1 2 3   │
 └─────────┘
     ↓
process each value

row
 ┌─────────┐
 │ 4 5 6   │
 └─────────┘
     ↓
process each value

...
```

This concept becomes important when working with:

* matrices
* NumPy
* image data
* scientific computing
* ML datasets

---

# 27. `for` loop with conditions

You can combine `for` and `if`.

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]

for number in numbers:

    if number % 2 == 0:
        print(number)
```

Output:

```text
2
4
6
```

You're saying:

> "Go through every number, but only process the even ones."

---

# 28. Example: process students

```python
students = [
    ("Ali", 80),
    ("Ahmed", 65),
    ("Sara", 92)
]

for name, marks in students:

    if marks >= 70:
        print(name, "Passed")

    else:
        print(name, "Needs improvement")
```

Output:

```text
Ali Passed
Ahmed Needs improvement
Sara Passed
```

This is much closer to how loops are actually used in applications.

---

# 29. `for` with a function

You can call functions inside loops.

```python
def square(number):
    return number ** 2


numbers = [1, 2, 3, 4, 5]

for number in numbers:
    print(square(number))
```

Output:

```text
1
4
9
16
25
```

This is a very common programming pattern:

```text
collection
    ↓
for
    ↓
function(item)
    ↓
result
```

---

# 30. `for` in data processing

Suppose you receive:

```python
prices = [100, 200, 300, 400]
```

You want to add 10% tax.

```python
for price in prices:

    tax = price * 0.10

    total = price + tax

    print(total)
```

Output:

```text
110
220
330
440
```

This is one of the most common uses of loops:

> Take every item → perform an operation.

---

# 31. Building a new list

Suppose:

```python
numbers = [1, 2, 3, 4, 5]
```

You want squares.

```python
squares = []

for number in numbers:
    squares.append(number ** 2)

print(squares)
```

Output:

```text
[1, 4, 9, 16, 25]
```

This is an extremely important programming pattern.

---

# 32. List comprehensions

Python has a shorter way to write the same thing:

```python
squares = [number ** 2 for number in numbers]
```

This is called a **list comprehension**.

Don't rush into comprehensions yet.

First become comfortable with:

```python
for
if
append
```

Then learn comprehensions.

They are essentially a more compact way of expressing certain loops.

---

# 33. `for` and files

Another real-world use:

```python
with open("data.txt") as file:

    for line in file:
        print(line)
```

You're processing the file **line by line**.

This is much better than manually managing indexes.

---

# 34. `for` and machine learning

You'll encounter loops everywhere in ML.

Conceptually:

```python
for sample in dataset:
    prediction = model(sample)
    calculate_error(prediction)
```

Or:

```python
for epoch in range(10):
    train_model()
```

Or:

```python
for batch in dataset:
    train_on_batch(batch)
```

Although modern ML libraries often hide these loops behind APIs, understanding `for` is fundamental.

---

# 35. `for` and physics

For example, suppose you want to calculate positions at different times:

```python
times = [0, 1, 2, 3, 4, 5]

for t in times:
    position = 0.5 * 9.8 * t**2
    print(t, position)
```

You're saying:

> For every time value, calculate the position.

This is a very natural `for` loop.

---

# 36. `for` vs `while — deeper comparison

Consider:

```python
for i in range(10):
    print(i)
```

This means:

> Iterate through the sequence generated by `range(10)`.

Whereas:

```python
i = 0

while i < 10:
    print(i)
    i += 1
```

means:

> Continue while `i < 10`.

Both can produce the same result.

But they express **different intentions**.

---

# 37. A common beginner mistake

Beginners often write:

```python
numbers = [10, 20, 30, 40]

for i in range(len(numbers)):
    print(numbers[i])
```

This works.

But usually you should simply write:

```python
for number in numbers:
    print(number)
```

Python's philosophy is:

> **Don't manually manage something Python can manage for you.**

---

# 38. When should you use `range(len(...))`?

Sometimes you genuinely need the index.

For example:

```python
numbers = [10, 20, 30]

for i in range(len(numbers)):
    numbers[i] *= 2
```

But even here, often there are better approaches.

If you need both index and value:

```python
for i, number in enumerate(numbers):
    print(i, number)
```

So:

```text
Need value only?
    ↓
for item in collection


Need index + value?
    ↓
enumerate(collection)
```

---

# 39. Important loop pattern

You'll see this everywhere:

```python
total = 0

for number in numbers:
    total += number
```

This is called an **accumulator pattern**.

For:

```python
numbers = [10, 20, 30]
```

the process is:

```text
total = 0

0 + 10 = 10
10 + 20 = 30
30 + 30 = 60
```

Final:

```text
60
```

---

# 40. Finding maximum manually

You can understand algorithms better by doing this manually:

```python
numbers = [10, 50, 20, 80, 30]

maximum = numbers[0]

for number in numbers:

    if number > maximum:
        maximum = number

print(maximum)
```

Output:

```text
80
```

Python already has:

```python
max(numbers)
```

but understanding the loop teaches you **how the algorithm works**.

---

# 41. Counting things

Example:

```python
numbers = [1, 2, 3, 4, 5, 6]

even_count = 0

for number in numbers:

    if number % 2 == 0:
        even_count += 1

print(even_count)
```

Output:

```text
3
```

This pattern is:

```text
Initialize counter
       ↓
Loop
       ↓
Condition?
       ↓
Yes → increment counter
```

You'll use this pattern constantly.

---

# 42. The four major `for` patterns

You should recognize these.

### 1. Process every item

```python
for item in collection:
    process(item)
```

### 2. Filter items

```python
for item in collection:

    if condition:
        process(item)
```

### 3. Accumulate

```python
total = 0

for item in collection:
    total += item
```

### 4. Search

```python
for item in collection:

    if item == target:
        break
```

These four patterns are extremely important.

---

# 43. `for` loop decision tree

When you see a problem, ask:

### Do I have a collection?

```text
List?
Tuple?
String?
Dictionary?
Set?
File?
```

If yes:

```python
for item in collection:
```

---

### Do I know exactly how many times?

For example:

```text
Repeat 10 times
Repeat 100 times
```

Use:

```python
for i in range(10):
```

---

### Do I need to keep going until something happens?

For example:

```text
until user exits
until valid input
until convergence
until game ends
```

That's usually:

```python
while
```

---

# 44. `for` vs `while — final mental model

Think of a **queue of students**.

If you say:

> "Call every student in the queue."

Use:

```python
for student in students:
    call(student)
```

You have a collection.

But if you say:

> "Keep calling students until the queue becomes empty."

You could naturally think in terms of:

```python
while students:
    student = students.pop(0)
```

The difference is **what controls the repetition**.

---

# 45. Summary

### `for`

```python
for item in collection:
    ...
```

Means:

> **Go through each item.**

### `range`

```python
for i in range(10):
```

Means:

> **Iterate through a sequence of numbers.**

### `break`

```python
break
```

Means:

> **Stop the entire loop.**

### `continue`

```python
continue
```

Means:

> **Skip this iteration and move to the next one.**

### `enumerate`

```python
for index, value in enumerate(items):
```

Means:

> **Give me both index and value.**

### Dictionary

```python
for key in data:
```

keys

```python
for value in data.values():
```

values

```python
for key, value in data.items():
```

keys + values

---

## The most important thing to master next

Since you've now learned both **`while` and `for`**, the next progression should be:

```text
for loop
   ↓
while loop
   ↓
break / continue
   ↓
range()
   ↓
enumerate()
   ↓
nested loops
   ↓
loop patterns
   ├── counting
   ├── accumulating
   ├── searching
   ├── filtering
   └── transforming
   ↓
List Comprehensions
   ↓
Iterators
   ↓
Generators
```
---
