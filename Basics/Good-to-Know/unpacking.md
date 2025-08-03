# Python Unpacking (Tuple, List & Dictionary)

---

# What is Unpacking?

Imagine you receive a gift box.

📦 Inside the box are:

- Laptop
- Charger
- Mouse

Normally you would open the box and remove each item one by one.

```python
box = ("Laptop", "Charger", "Mouse")

laptop = box[0]
charger = box[1]
mouse = box[2]
```

Python gives us a much cleaner way.

```python
laptop, charger, mouse = box
```

This is called **unpacking**.

Instead of accessing indexes individually, Python automatically distributes the values into variables.

---

# Why do we need unpacking?

Without unpacking

```python
student = ("Ali", 20, "Physics")

name = student[0]
age = student[1]
department = student[2]
```

With unpacking

```python
name, age, department = student
```

Cleaner
More readable
Less typing
Less mistakes

---

# Tuple Unpacking

Suppose every employee record is stored like this.

```python
employee = ("John", 28, "Developer")
```

Instead of

```python
employee[0]
employee[1]
employee[2]
```

We do

```python
name, age, job = employee

print(name)
print(age)
print(job)
```

Output

```
John
28
Developer
```

---

# Real World Example

Imagine HR software.

Each employee

```python
employee = ("Sarah", "Manager", 85000)
```

Instead of

```python
print(employee[0])
print(employee[1])
print(employee[2])
```

Use

```python
name, position, salary = employee

print(name)
print(position)
print(salary)
```

Much easier to understand.

---

# Swapping Variables

Without unpacking

```python
a = 10
b = 20

temp = a
a = b
b = temp
```

Python

```python
a = 10
b = 20

a, b = b, a

print(a)
print(b)
```

Output

```
20
10
```

One of the most common uses of unpacking.

---

# Returning Multiple Values

Functions often return tuples.

```python
def get_user():
    return "Ali", 22
```

Receive values

```python
name, age = get_user()

print(name)
print(age)
```

Output

```
Ali
22
```

Internally

Python actually returns

```python
("Ali", 22)
```

and unpacks it automatically.

---

# Loop Unpacking

Suppose

```python
students = [
    ("Ali", 80),
    ("Sara", 95),
    ("Ahmed", 70)
]
```

Without unpacking

```python
for student in students:
    print(student[0], student[1])
```

With unpacking

```python
for name, marks in students:
    print(name, marks)
```

Output

```
Ali 80
Sara 95
Ahmed 70
```

Much cleaner.

---

# List Unpacking

Lists can also be unpacked.

```python
numbers = [10, 20, 30]

a, b, c = numbers

print(a)
print(b)
print(c)
```

Output

```
10
20
30
```

---

# Real World Example

Shopping cart

```python
cart = ["Apple", "Banana", "Orange"]

first, second, third = cart

print(first)
```

Output

```
Apple
```

---

# Number of Variables Must Match

Correct

```python
numbers = [1, 2, 3]

a, b, c = numbers
```

Wrong

```python
a, b = [1,2,3]
```

Error

```
ValueError:
too many values to unpack
```

Similarly

```python
a,b,c = [1,2]
```

Error

```
not enough values to unpack
```

---

# Star (\*) Unpacking

Sometimes we don't know how many items exist.

Example

```python
numbers = [1,2,3,4,5]
```

Suppose we only want first value.

```python
first, *others = numbers

print(first)
print(others)
```

Output

```
1
[2,3,4,5]
```

Python collects remaining values into a list.

---

Another example

```python
first, second, *remaining = [10,20,30,40,50]
```

Output

```
first = 10

second = 20

remaining = [30,40,50]
```

---

Middle unpacking

```python
first, *middle, last = [1,2,3,4,5]
```

Output

```
first = 1

middle = [2,3,4]

last = 5
```

Very useful.

---

# Real World Example

Suppose attendance sheet

```python
students = [
    "Ali",
    "Ahmed",
    "Sara",
    "Usman",
    "Hamza"
]
```

Teacher only needs class representative.

```python
representative, *others = students

print(representative)
```

Output

```
Ali
```

---

# Ignoring Values

Sometimes we don't need every value.

```python
student = ("Ali",20,"Physics")
```

Need only name.

```python
name, _, _ = student

print(name)
```

Output

```
Ali
```

The underscore `_` is a common convention for "ignore this value".

---

Another example

```python
date = (6,8,2026)

day, month, year = date
```

Need only year

```python
_, _, year = date
```

---

# Nested Unpacking

Suppose

```python
person = ("Ali", (22, "Physics"))
```

Instead of

```python
person[1][0]
```

Use

```python
name, (age, department) = person

print(name)
print(age)
print(department)
```

Output

```
Ali
22
Physics
```

---

# Dictionary Unpacking

This is slightly different.

Dictionary

```python
student = {
    "name":"Ali",
    "age":20,
    "city":"Karachi"
}
```

---

## Iterating Keys

```python
for key in student:
    print(key)
```

Output

```
name
age
city
```

---

## Unpacking Keys

```python
a, b, c = student

print(a)
```

Output

```
name
```

Notice

Dictionary unpacking without methods unpacks **keys**, not values.

---

## Getting Keys and Values Together

```python
for key, value in student.items():
    print(key, value)
```

Output

```
name Ali
age 20
city Karachi
```

This is one of the most common interview questions.

---

# Dictionary Merge using \*\*

Suppose

```python
student = {
    "name":"Ali",
    "age":20
}

marks = {
    "math":95,
    "physics":88
}
```

Merge them

```python
record = {**student, **marks}

print(record)
```

Output

```python
{
'name':'Ali',
'age':20,
'math':95,
'physics':88
}
```

---

# Passing Dictionary to Functions

Suppose

```python
def introduce(name, age):
    print(name, age)
```

Dictionary

```python
student = {
    "name":"Ali",
    "age":20
}
```

Instead of

```python
introduce(student["name"], student["age"])
```

Use

```python
introduce(**student)
```

Python converts

```python
{
"name":"Ali",
"age":20
}
```

into

```python
introduce(name="Ali", age=20)
```

This is called **keyword argument unpacking**.

---

# List Unpacking in Functions

Suppose

```python
def add(a,b,c):
    return a+b+c
```

List

```python
numbers = [10,20,30]
```

Instead of

```python
add(numbers[0], numbers[1], numbers[2])
```

Use

```python
add(*numbers)
```

Equivalent to

```python
add(10,20,30)
```

---

# Real Backend Example

Imagine an Express-like Python backend (e.g., Flask or FastAPI) receiving user data:

```python
user = {
    "name": "Ali",
    "email": "ali@example.com",
    "age": 21
}
```

A function to create a user:

```python
def create_user(name, email, age):
    print(f"Creating {name}")
```

Call it directly:

```python
create_user(**user)
```

This avoids manually extracting each field and scales well when many parameters exist.

---

# Machine Learning Example

Many ML libraries accept configuration dictionaries.

```python
params = {
    "learning_rate": 0.01,
    "epochs": 100,
    "batch_size": 32
}
```

```python
def train_model(learning_rate, epochs, batch_size):
    print("Training...")
```

Simply write:

```python
train_model(**params)
```

This makes experiments easier because you can store configurations in dictionaries and reuse them.

---

# Common Interview Questions

### Q1. Difference between `*` and `**`?

| Symbol | Used For                                              | Example        |
| ------ | ----------------------------------------------------- | -------------- |
| `*`    | Positional unpacking (lists, tuples, other iterables) | `func(*nums)`  |
| `**`   | Keyword unpacking (dictionaries)                      | `func(**data)` |

---

### Q2. Why does `a, b = [1, 2, 3]` fail?

Because there are **3 values** but only **2 variables**. Python raises:

```text
ValueError: too many values to unpack
```

---

### Q3. Why is `*rest` useful?

It captures any remaining items when you don't know the exact length of the iterable.

```python
first, *rest = [1, 2, 3, 4, 5]
# first = 1
# rest = [2, 3, 4, 5]
```

---

### Q4. Can dictionaries be unpacked with `*`?

Yes, but `*dict` iterates over the **keys**, while `**dict` unpacks key-value pairs as keyword arguments or when merging dictionaries.

```python
student = {"name": "Ali", "age": 20}

print(*student)      # name age
print({**student})   # {'name': 'Ali', 'age': 20}
```

---

# Cheat Sheet

| Syntax                    | Meaning                                 |
| ------------------------- | --------------------------------------- |
| `a, b = (1, 2)`           | Tuple unpacking                         |
| `a, b = [1, 2]`           | List unpacking                          |
| `a, *rest = nums`         | Capture remaining items                 |
| `first, *mid, last = seq` | Unpack beginning, middle, and end       |
| `for k, v in d.items():`  | Unpack dictionary key-value pairs       |
| `func(*lst)`              | Pass list/tuple as positional arguments |
| `func(**d)`               | Pass dictionary as keyword arguments    |
| `{**d1, **d2}`            | Merge dictionaries                      |

## Key Takeaways

- **Unpacking** lets Python distribute values from an iterable into variables.
- **Tuples and lists** are unpacked positionally.
- The `*` operator collects leftover items or expands iterables into positional arguments.
- **Dictionaries** unpack to **keys** by default, but `**` expands key-value pairs into keyword arguments or merges dictionaries.
- Unpacking makes code more readable, reduces indexing, and is widely used in backend frameworks, data processing, APIs, and machine learning codebases.
