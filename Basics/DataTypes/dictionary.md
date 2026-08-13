# Python Dictionaries — From Beginner to Advanced

If **List = collection of values** and **Set = collection of unique values**, then:

> **Dictionary = collection of `key → value` pairs.**

Think of a real-world dictionary:

```text
Word       → Meaning
"Python"   → "Programming language"
"Apple"    → "Fruit"
```

Python's dictionary works similarly:

```python
student = {
    "name": "Ali",
    "age": 22,
    "grade": "A"
}
```

Here:

```text
key       value
 ↓          ↓
"name" → "Ali"
"age"  → 22
"grade" → "A"
```

---

# 1. Why do we need dictionaries?

Suppose you have a student:

```python
student = ["Ali", 22, "A"]
```

What does each value mean?

You have to remember:

```text
index 0 → name
index 1 → age
index 2 → grade
```

That's not very descriptive.

A dictionary makes the relationship explicit:

```python
student = {
    "name": "Ali",
    "age": 22,
    "grade": "A"
}
```

Now it's obvious:

```text
name  → Ali
age   → 22
grade → A
```

This is why dictionaries are one of the **most important data structures in Python**.

---

# 2. Creating a Dictionary

Use `{}` with `key: value` pairs:

```python
student = {
    "name": "Ali",
    "age": 22,
    "city": "Karachi"
}
```

Another example:

```python
car = {
    "brand": "Toyota",
    "model": "Corolla",
    "year": 2025
}
```

---

# 3. Dictionary syntax

The basic structure is:

```python
dictionary = {
    key: value,
    key: value,
    key: value
}
```

For example:

```python
student = {
    "name": "Ali",
    "age": 22,
    "marks": 85
}
```

Here:

```text
"name"  → key
"Ali"   → value

"age"   → key
22      → value

"marks" → key
85      → value
```

---

# 4. Accessing values

Use the key:

```python
student = {
    "name": "Ali",
    "age": 22
}

print(student["name"])
```

Output:

```text
Ali
```

And:

```python
print(student["age"])
```

Output:

```text
22
```

Think:

```python
student["name"]
```

as:

> "Give me the value associated with the key `name`."

---

# 5. Dictionary vs List

Compare:

### List

```python
student = ["Ali", 22, 85]
```

You access using:

```python
student[0]
student[1]
student[2]
```

You need to remember what each position means.

### Dictionary

```python
student = {
    "name": "Ali",
    "age": 22,
    "marks": 85
}
```

You access using meaningful keys:

```python
student["name"]
student["age"]
student["marks"]
```

This is much easier to understand.

---

# 6. Keys must be unique

This is important.

You can't meaningfully have:

```python
student = {
    "name": "Ali",
    "name": "Ahmed"
}
```

Python keeps only the last value:

```text
{'name': 'Ahmed'}
```

A dictionary can have each key only once.

---

# 7. Values can be duplicated

Keys must be unique, but values don't have to be.

This is completely valid:

```python
students = {
    "Ali": "A",
    "Ahmed": "A",
    "Sara": "A"
}
```

Three different keys have the same value.

---

# 8. Keys and values can have different types

Example:

```python
data = {
    "name": "Ali",
    "age": 22,
    "marks": 85.5,
    "passed": True
}
```

So values can be:

```text
string
integer
float
boolean
list
tuple
set
dictionary
objects
...
```

For example:

```python
student = {
    "name": "Ali",
    "skills": ["Python", "MongoDB", "React"],
    "marks": [80, 90, 85]
}
```

---

# 9. Dictionary keys

Keys need to be **hashable**.

Common valid keys:

```python
"name"
42
3.14
True
(1, 2)
```

For example:

```python
data = {
    1: "one",
    2: "two",
    3: "three"
}
```

You generally won't use complex keys at the beginner level, but the important rule is:

> **Dictionary keys must be hashable.**

This connects directly to the Big-O and set discussion.

---

# 10. Adding a new item

Suppose:

```python
student = {
    "name": "Ali",
    "age": 22
}
```

Add:

```python
student["grade"] = "A"
```

Now:

```python
{
    "name": "Ali",
    "age": 22,
    "grade": "A"
}
```

---

# 11. Updating a value

If the key already exists:

```python
student["age"] = 23
```

The existing value changes.

Before:

```text
age → 22
```

After:

```text
age → 23
```

So:

```python
student["age"] = 23
```

can mean:

> Add the key if it doesn't exist, otherwise update its value.

---

# 12. `get()` — very important

Suppose:

```python
student = {
    "name": "Ali",
    "age": 22
}
```

You do:

```python
print(student["grade"])
```

But `"grade"` doesn't exist.

Python raises:

```text
KeyError
```

Instead, you can use:

```python
print(student.get("grade"))
```

Result:

```text
None
```

This is safer when the key might not exist.

---

# 13. `get()` with a default value

You can provide a fallback:

```python
grade = student.get("grade", "Not available")

print(grade)
```

Output:

```text
Not available
```

Think:

```python
dictionary.get(key, default)
```

means:

> "Give me this value. If the key doesn't exist, give me the default."

This is extremely useful in real applications.

---

# 14. Checking if a key exists

Use:

```python
if "name" in student:
    print("Name exists")
```

Example:

```python
student = {
    "name": "Ali",
    "age": 22
}

if "grade" in student:
    print(student["grade"])
else:
    print("Grade not available")
```

Output:

```text
Grade not available
```

Important:

```python
"name" in student
```

checks **keys**, not values.

---

# 15. Checking values

If you want to check values:

```python
"A" in student.values()
```

Example:

```python
student = {
    "Ali": "A",
    "Ahmed": "B"
}

print("A" in student.values())
```

Output:

```text
True
```

---

# 16. Removing an item

Use:

```python
del
```

Example:

```python
student = {
    "name": "Ali",
    "age": 22,
    "grade": "A"
}

del student["age"]
```

Now:

```python
{
    "name": "Ali",
    "grade": "A"
}
```

---

# 17. `pop()`

Another way:

```python
age = student.pop("age")
```

This does two things:

1. Removes `"age"`
2. Returns its value

Example:

```python
student = {
    "name": "Ali",
    "age": 22
}

age = student.pop("age")

print(age)
```

Output:

```text
22
```

And `"age"` is now removed.

---

# 18. `pop()` with a default

You can avoid an error if the key doesn't exist:

```python
age = student.pop("age", None)
```

If `"age"` exists → returns the value.

If it doesn't → returns `None`.

---

# 19. `clear()`

Remove everything:

```python
student.clear()
```

Now:

```python
{}
```

---

# 20. `keys()`

Get all keys:

```python
student = {
    "name": "Ali",
    "age": 22,
    "grade": "A"
}

print(student.keys())
```

Conceptually:

```text
name
age
grade
```

You can iterate over them:

```python
for key in student.keys():
    print(key)
```

---

# 21. `values()`

Get all values:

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

# 22. `items()` — extremely important

If you want both key and value:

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

This is one of the most common dictionary patterns you'll use.

Memorize:

```python
for key, value in dictionary.items():
```

---

# 23. Dictionary looping

There are three main ways.

### Keys

```python
for key in student:
    print(key)
```

### Values

```python
for value in student.values():
    print(value)
```

### Both

```python
for key, value in student.items():
    print(key, value)
```

Think:

```text
dictionary
    │
    ├── keys()
    │      ↓
    │    keys
    │
    ├── values()
    │      ↓
    │    values
    │
    └── items()
           ↓
       key + value
```

---

# 24. Nested dictionaries

This is where dictionaries become extremely powerful.

You can put dictionaries inside dictionaries.

```python
students = {
    "student1": {
        "name": "Ali",
        "age": 22,
        "marks": 85
    },

    "student2": {
        "name": "Ahmed",
        "age": 23,
        "marks": 90
    }
}
```

Now:

```python
print(students["student1"]["name"])
```

Output:

```text
Ali
```

And:

```python
print(students["student2"]["marks"])
```

Output:

```text
90
```

---

# 25. Why nested dictionaries matter

This structure is extremely common in:

* JSON
* REST APIs
* MongoDB
* configuration files
* ML datasets
* web applications
* API responses

For example, an API might return:

```python
user = {
    "id": 101,
    "name": "Ali",
    "profile": {
        "age": 22,
        "city": "Karachi"
    }
}
```

You access:

```python
user["profile"]["city"]
```

---

# 26. Dictionary containing a list

Also very common:

```python
student = {
    "name": "Ali",
    "skills": [
        "Python",
        "MongoDB",
        "React"
    ]
}
```

Access:

```python
print(student["skills"])
```

Or:

```python
print(student["skills"][0])
```

Output:

```text
Python
```

So Python collections can be nested inside each other.

---

# 27. List of dictionaries

This is another extremely important structure.

```python
students = [
    {
        "name": "Ali",
        "age": 22
    },

    {
        "name": "Ahmed",
        "age": 23
    },

    {
        "name": "Sara",
        "age": 21
    }
]
```

Now:

```python
for student in students:
    print(student["name"])
```

Output:

```text
Ali
Ahmed
Sara
```

This structure is extremely common in backend development and data science.

---

# 28. Real-world example — users

Imagine your backend receives users:

```python
users = [
    {
        "id": 1,
        "name": "Ali",
        "role": "admin"
    },
    {
        "id": 2,
        "name": "Ahmed",
        "role": "user"
    }
]
```

You can find admins:

```python
for user in users:

    if user["role"] == "admin":
        print(user["name"])
```

Output:

```text
Ali
```

This is very close to real backend code.

---

# 29. Dictionary + `for` loop

Suppose:

```python
prices = {
    "apple": 100,
    "banana": 50,
    "mango": 200
}
```

Print everything:

```python
for fruit, price in prices.items():
    print(fruit, price)
```

Output:

```text
apple 100
banana 50
mango 200
```

Calculate total:

```python
total = 0

for price in prices.values():
    total += price

print(total)
```

Output:

```text
350
```

---

# 30. Dictionary comprehension

Just like lists and sets, dictionaries have comprehensions.

Suppose:

```python
numbers = [1, 2, 3, 4, 5]
```

Create:

```text
number → square
```

using:

```python
squares = {
    number: number ** 2
    for number in numbers
}
```

Result:

```python
{
    1: 1,
    2: 4,
    3: 9,
    4: 16,
    5: 25
}
```

The pattern is:

```python
{
    key_expression: value_expression
    for item in iterable
}
```

---

# 31. Dictionary comprehension with condition

```python
numbers = range(1, 11)

even_squares = {
    x: x ** 2
    for x in numbers
    if x % 2 == 0
}
```

Result:

```python
{
    2: 4,
    4: 16,
    6: 36,
    8: 64,
    10: 100
}
```

Don't worry if this syntax initially looks strange. It becomes easy with practice.

---

# 32. A very useful dictionary pattern — counting

Suppose:

```python
letters = "hello"
```

You want:

```text
h → 1
e → 1
l → 2
o → 1
```

You can do:

```python
counts = {}

for letter in letters:

    if letter not in counts:
        counts[letter] = 1
    else:
        counts[letter] += 1

print(counts)
```

Result:

```python
{
    "h": 1,
    "e": 1,
    "l": 2,
    "o": 1
}
```

This is a **fundamental dictionary pattern**.

---

# 33. Why does this work?

Initially:

```text
counts = {}
```

First character:

```text
h
```

Not present:

```python
counts["h"] = 1
```

Now:

```text
{"h": 1}
```

Next:

```text
e
```

Now:

```text
{"h": 1, "e": 1}
```

Next:

```text
l
```

Then another `l`.

This time:

```python
counts["l"] += 1
```

So:

```text
l → 2
```

This pattern appears everywhere in algorithms.

---

# 34. Easier counting with `.get()`

The previous example can be simplified:

```python
counts = {}

for letter in "hello":
    counts[letter] = counts.get(letter, 0) + 1

print(counts)
```

The important idea:

```python
counts.get(letter, 0)
```

means:

> "Give me the current count; if it doesn't exist, use 0."

Then:

```python
+ 1
```

increments it.

This is a very useful pattern to learn.

---

# 35. Dictionary as a lookup table

This is perhaps the **most important conceptual use**.

Suppose you have:

```python
grades = {
    "A": 90,
    "B": 80,
    "C": 70,
    "D": 60
}
```

Instead of:

```python
if grade == "A":
    marks = 90
elif grade == "B":
    marks = 80
...
```

you can simply:

```python
marks = grades["A"]
```

This is called a **lookup table**.

---

# 36. Another lookup example

Suppose:

```python
http_status = {
    200: "OK",
    404: "Not Found",
    500: "Server Error"
}
```

Then:

```python
print(http_status[404])
```

Output:

```text
Not Found
```

This pattern is extremely common in backend development.

---

# 37. Dictionary and JSON

If you've worked with Express/Node.js, this will look very familiar.

JSON:

```json
{
    "name": "Ali",
    "age": 22,
    "skills": ["Python", "MongoDB"]
}
```

Python represents this concept naturally using a dictionary:

```python
{
    "name": "Ali",
    "age": 22,
    "skills": ["Python", "MongoDB"]
}
```

This is why dictionaries are extremely important for:

* REST APIs
* JSON
* databases
* web development

---

# 38. Dictionary vs MongoDB document

Since you're learning MongoDB, this connection is useful.

A Python dictionary:

```python
user = {
    "name": "Ali",
    "age": 22,
    "skills": ["Python", "MongoDB"]
}
```

looks very similar conceptually to a MongoDB document:

```text
{
    name: "Ali",
    age: 22,
    skills: ["Python", "MongoDB"]
}
```

Both represent structured **key-value data**.

---

# 39. Dictionary and Big O

This connects directly to what you learned earlier.

When you do:

```python
user["name"]
```

dictionary lookup is **average-case O(1)**.

Similarly:

```python
"name" in user
```

is average-case **O(1)**.

Why?

Because Python dictionaries use a **hash table** internally.

Conceptually:

```text
key
 ↓
hash function
 ↓
hash value
 ↓
location
 ↓
value
```

Instead of scanning every key.

---

# 40. Why dictionary keys need to be hashable

Remember:

```python
data = {
    "name": "Ali"
}
```

Python needs to convert the key into a hash.

Conceptually:

```text
"name"
   ↓
hash()
   ↓
number
   ↓
lookup location
```

That's why mutable objects like lists cannot normally be dictionary keys:

```python
data = {
    [1, 2]: "hello"
}
```

This doesn't work.

But a tuple can:

```python
data = {
    (1, 2): "hello"
}
```

because tuples can be hashable when their contents are hashable.

---

# 41. Dictionary methods you should know

| Method         | Purpose                       |
| -------------- | ----------------------------- |
| `get()`        | Safely retrieve value         |
| `keys()`       | Get keys                      |
| `values()`     | Get values                    |
| `items()`      | Get key-value pairs           |
| `update()`     | Add/update multiple items     |
| `pop()`        | Remove a key and return value |
| `popitem()`    | Remove a key-value pair       |
| `clear()`      | Remove everything             |
| `setdefault()` | Get value or create default   |

The most important initially are:

```python
get()
keys()
values()
items()
update()
pop()
```

---

# 42. `update()`

Suppose:

```python
student = {
    "name": "Ali",
    "age": 22
}
```

You can do:

```python
student.update({
    "age": 23,
    "grade": "A"
})
```

Now:

```python
{
    "name": "Ali",
    "age": 23,
    "grade": "A"
}
```

Notice:

* `age` was updated
* `grade` was added

---

# 43. `setdefault()`

This one is useful but slightly more advanced.

```python
student = {
    "name": "Ali"
}

student.setdefault("grade", "Not assigned")
```

Now:

```python
{
    "name": "Ali",
    "grade": "Not assigned"
}
```

But if `"grade"` already exists:

```python
student.setdefault("grade", "B")
```

it won't overwrite the existing value.

---

# 44. Nested dictionary example

Let's build a more realistic structure:

```python
university = {
    "students": {
        "S001": {
            "name": "Ali",
            "age": 22,
            "department": "Physics"
        },

        "S002": {
            "name": "Ahmed",
            "age": 23,
            "department": "Computer Science"
        }
    }
}
```

Access:

```python
print(university["students"]["S001"]["name"])
```

Output:

```text
Ali
```

This kind of nesting appears frequently in real applications.

---

# 45. Don't over-nest dictionaries

Although Python allows deeply nested structures:

```python
data["a"]["b"]["c"]["d"]["e"]
```

this can become difficult to maintain.

In real applications, you'll often use:

* classes
* dataclasses
* Pydantic models
* database models
* structured schemas

when data becomes complicated.

For now, understand nested dictionaries because you'll encounter them everywhere.

---

# 46. Dictionary vs Set — important distinction

They both use `{}` syntax, which can confuse beginners.

### Set

```python
numbers = {1, 2, 3}
```

Means:

```text
values only
```

### Dictionary

```python
student = {
    "name": "Ali",
    "age": 22
}
```

Means:

```text
key → value
```

Python knows it's a dictionary because of the `:`.

```text
Set:
{1, 2, 3}


Dictionary:
{"name": "Ali", "age": 22}
```

---

# 47. Four Python collections together

You should now have this mental model:

```text
              PYTHON COLLECTIONS
                     │
        ┌────────────┼────────────┐
        ↓            ↓            ↓
      LIST         TUPLE         SET
        │            │            │
    [1,2,3]       (1,2,3)      {1,2,3}
        │            │            │
   ordered       ordered       unique
   mutable       immutable     mutable


                 DICTIONARY
                      │
                      ↓
             {"name": "Ali"}
                      │
                  key → value
```

---

# 48. When should you use what?

### Use a List when:

You need:

```text
ordered collection
duplicates
indexing
```

Example:

```python
students = ["Ali", "Ahmed", "Ali"]
```

---

### Use a Tuple when:

You need:

```text
ordered
immutable
fixed collection
```

Example:

```python
coordinates = (24.86, 67.01)
```

---

### Use a Set when:

You need:

```text
unique values
membership testing
set operations
```

Example:

```python
unique_users = set(users)
```

---

### Use a Dictionary when:

You need:

```text
key → value relationship
lookup
structured data
```

Example:

```python
user = {
    "name": "Ali",
    "age": 22
}
```

---

# 49. Practice problems

Try these yourself.

### Problem 1 — Student

Create:

```python
student = {
    "name": "Ali",
    "age": 22,
    "marks": 85
}
```

Then:

1. Print the name.
2. Change age to 23.
3. Add `"grade": "A"`.
4. Delete marks.

---

### Problem 2 — Counting

Given:

```python
text = "programming"
```

Create a dictionary that counts how many times each character occurs.

Expected concept:

```text
p → 1
r → 2
o → 1
g → 2
...
```

---

### Problem 3 — Filtering

Given:

```python
students = {
    "Ali": 85,
    "Ahmed": 65,
    "Sara": 92,
    "John": 55
}
```

Print only students whose marks are greater than or equal to 70.

---

### Problem 4 — Lookup table

Create:

```python
grades = {
    "A": 90,
    "B": 80,
    "C": 70,
    "D": 60
}
```

Ask the user for a grade and print its corresponding marks.

---

# 50. The big picture

You now have the four fundamental Python collection types:

```text
LIST
    ↓
[10, 20, 30]
    ↓
Ordered, mutable, duplicates


TUPLE
    ↓
(10, 20, 30)
    ↓
Ordered, immutable


SET
    ↓
{10, 20, 30}
    ↓
Unique values, fast membership


DICTIONARY
    ↓
{"age": 22}
    ↓
Key → Value
```

And the **most important dictionary mental model** is:

> **A dictionary is a lookup table: give it a key, and it gives you the associated value.**

For example:

```python
users = {
    101: "Ali",
    102: "Ahmed",
    103: "Sara"
}

print(users[102])
```

Output:

```text
Ahmed
```

That simple idea—**key → value lookup**—is the foundation for understanding Python dictionaries, JSON, API data, MongoDB documents, caching, hash tables, and eventually many important data structures and algorithms.
