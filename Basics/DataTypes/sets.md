# Python Sets — From Beginner to Advanced

A **set** in Python is a collection used to store **unique values**.

The easiest mental model:

> **Set = a bag where duplicate items automatically disappear.**

For example:

```python
numbers = {1, 2, 3, 2, 1, 4}

print(numbers)
```

You might get:

```text
{1, 2, 3, 4}
```

The duplicates are removed automatically.

---

# 1. Why do we need Sets?

Suppose you have:

```python
students = ["Ali", "Ahmed", "Ali", "Sara", "Ahmed"]
```

You want only the unique names.

With a list, you'd have to manually check duplicates.

With a set:

```python
students = {"Ali", "Ahmed", "Ali", "Sara", "Ahmed"}

print(students)
```

Result:

```text
{"Ali", "Ahmed", "Sara"}
```

So one of the main purposes of a set is:

> **Store unique elements.**

---

# 2. Creating a Set

Use curly braces:

```python
numbers = {1, 2, 3, 4}
```

Another example:

```python
fruits = {"apple", "banana", "mango"}
```

You can also create an empty set using:

```python
my_set = set()
```

⚠️ This is important.

Don't do:

```python
my_set = {}
```

because `{}` creates an **empty dictionary**, not a set.

```python
type({})
```

gives:

```text
dict
```

while:

```python
type(set())
```

gives:

```text
set
```

---

# 3. Sets automatically remove duplicates

```python
numbers = {1, 2, 2, 3, 3, 3, 4}

print(numbers)
```

Output conceptually:

```text
{1, 2, 3, 4}
```

This makes sets extremely useful for removing duplicates.

---

# 4. Converting a List to a Set

Suppose:

```python
numbers = [1, 2, 2, 3, 4, 4, 5]
```

Convert it:

```python
unique_numbers = set(numbers)

print(unique_numbers)
```

Result:

```text
{1, 2, 3, 4, 5}
```

This is one of the most common uses of sets.

---

# 5. Set vs List

This distinction is very important.

### List

```python
numbers = [1, 2, 3, 2]
```

Allows duplicates:

```text
1
2
3
2
```

### Set

```python
numbers = {1, 2, 3, 2}
```

Duplicates removed:

```text
1
2
3
```

Think:

```text
LIST
↓
Ordered collection
Duplicates allowed
Indexing available


SET
↓
Unique collection
Duplicates NOT allowed
No indexing
```

---

# 6. Sets are unordered

Consider:

```python
numbers = {10, 20, 30, 40}
```

You should **not depend on a particular order** when working with a set.

Don't think:

```text
first item = 10
second item = 20
...
```

Instead think:

> "I have a collection of unique values."

That's the important property.

---

# 7. Sets don't support indexing

This doesn't work:

```python
numbers = {10, 20, 30}

print(numbers[0])
```

You'll get an error because sets don't support indexing.

Compare:

```python
numbers = [10, 20, 30]

print(numbers[0])
```

This works because lists are indexed.

---

# 8. Checking membership

One of the **most important uses of sets** is checking whether something exists.

```python
students = {"Ali", "Ahmed", "Sara"}

print("Ali" in students)
```

Output:

```text
True
```

And:

```python
print("John" in students)
```

Output:

```text
False
```

You can also use:

```python
"Ali" not in students
```

---

# 9. Why are sets good for membership checking?

Suppose you have:

```python
students = ["Ali", "Ahmed", "Sara", "John", "Usman"]
```

and want to check:

```python
"John" in students
```

Python may have to look through the list.

Conceptually:

```text
Ali?      No
Ahmed?    No
Sara?     No
John?     YES
```

For a set:

```python
students = {"Ali", "Ahmed", "Sara", "John", "Usman"}

"John" in students
```

Sets are designed to make membership testing very efficient.

This is one reason you'll see sets frequently in:

* backend programming
* data processing
* algorithms
* ML preprocessing
* deduplication

---

# 10. Adding elements

Use:

```python
.add()
```

Example:

```python
fruits = {"apple", "banana"}

fruits.add("mango")

print(fruits)
```

Now the set contains:

```text
apple
banana
mango
```

---

# 11. Adding a duplicate

Interesting behavior:

```python
fruits = {"apple", "banana"}

fruits.add("apple")

print(fruits)
```

Nothing happens.

Why?

Because sets only contain unique values.

---

# 12. Adding multiple elements

Use:

```python
.update()
```

Example:

```python
fruits = {"apple", "banana"}

fruits.update(["mango", "orange", "grapes"])

print(fruits)
```

Now:

```text
apple
banana
mango
orange
grapes
```

You can update with another set:

```python
fruits.update({"kiwi", "watermelon"})
```

---

# 13. Removing elements

Use:

```python
.remove()
```

Example:

```python
fruits = {"apple", "banana", "mango"}

fruits.remove("banana")

print(fruits)
```

Now:

```text
apple
mango
```

---

# 14. `remove()` vs `discard()`

This is important.

### `remove()`

```python
fruits.remove("orange")
```

If `"orange"` doesn't exist, Python raises an error.

### `discard()`

```python
fruits.discard("orange")
```

If `"orange"` doesn't exist, nothing happens.

So:

```text
remove()
↓
Element MUST exist


discard()
↓
Element may or may not exist
```

---

# 15. `pop()`

You can also use:

```python
fruits.pop()
```

This removes and returns an arbitrary element.

Example:

```python
fruits = {"apple", "banana", "mango"}

item = fruits.pop()

print(item)
print(fruits)
```

Don't use `pop()` when you need a particular item.

Remember:

> Sets don't provide positional access.

---

# 16. Clearing a set

To remove everything:

```python
fruits.clear()
```

Example:

```python
fruits = {"apple", "banana", "mango"}

fruits.clear()

print(fruits)
```

Result:

```text
set()
```

---

# 17. Set operations — the really important part

Sets become **very powerful** when you use mathematical set operations.

Suppose:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
```

We can perform:

```text
Union
Intersection
Difference
Symmetric Difference
```

These are extremely important.

---

# 18. Union

Union means:

> **Everything from both sets.**

Mathematically:

```text
A ∪ B
```

Python:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A.union(B)

print(result)
```

Result:

```text
{1, 2, 3, 4, 5, 6}
```

You can also use:

```python
result = A | B
```

So:

```text
A.union(B)
```

and:

```text
A | B
```

mean the same thing.

---

# 19. Real-world union

Imagine:

```python
python_students = {"Ali", "Ahmed", "Sara"}

java_students = {"Sara", "John", "Usman"}
```

All students:

```python
all_students = python_students | java_students
```

Result:

```text
Ali
Ahmed
Sara
John
Usman
```

Notice `Sara` appears only once.

That's exactly what we want.

---

# 20. Intersection

Intersection means:

> **What exists in BOTH sets?**

Mathematically:

```text
A ∩ B
```

Python:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = A.intersection(B)

print(result)
```

Result:

```text
{3, 4}
```

Shortcut:

```python
result = A & B
```

---

# 21. Real-world intersection

Suppose:

```python
python_students = {"Ali", "Ahmed", "Sara"}
ml_students = {"Sara", "John", "Ali"}
```

Who is studying **both**?

```python
both = python_students & ml_students
```

Result:

```text
Ali
Sara
```

This is a very practical use of sets.

---

# 22. Difference

Difference means:

> **What exists in A but NOT in B?**

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A - B)
```

Result:

```text
{1, 2}
```

Because:

```text
A:
1 2 3 4

B:
    3 4 5 6

A - B:
1 2
```

---

# 23. Difference is directional

This is very important.

```python
A - B
```

is not necessarily equal to:

```python
B - A
```

For example:

```python
A = {1, 2, 3}
B = {2, 3, 4}
```

Then:

```python
A - B
```

gives:

```text
{1}
```

while:

```python
B - A
```

gives:

```text
{4}
```

Think:

> **A - B = things that belong to A only.**

---

# 24. Real-world difference

Suppose:

```python
all_students = {"Ali", "Ahmed", "Sara", "John"}
submitted = {"Ali", "Sara"}
```

Who has **not submitted**?

```python
not_submitted = all_students - submitted
```

Result:

```text
Ahmed
John
```

Very useful.

---

# 25. Symmetric Difference

This one sounds complicated but is simple.

It means:

> **Items that are in either set, but NOT in both.**

Mathematically:

```text
A △ B
```

Python:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A.symmetric_difference(B))
```

Result:

```text
{1, 2, 5, 6}
```

Shortcut:

```python
A ^ B
```

Think:

```text
A only + B only
```

but exclude the common elements.

---

# 26. Visualizing the four operations

Suppose:

```text
A = {1, 2, 3, 4}

B = {3, 4, 5, 6}
```

### Union

```text
A ∪ B

{1, 2, 3, 4, 5, 6}
```

### Intersection

```text
A ∩ B

{3, 4}
```

### A difference B

```text
A - B

{1, 2}
```

### B difference A

```text
B - A

{5, 6}
```

### Symmetric difference

```text
A △ B

{1, 2, 5, 6}
```

---

# 27. Subset

A set `A` is a **subset** of `B` if every element of A exists in B.

Example:

```python
A = {1, 2}
B = {1, 2, 3, 4}
```

Then:

```python
A.issubset(B)
```

returns:

```text
True
```

You can also use:

```python
A <= B
```

---

# 28. Superset

The opposite concept.

If B contains everything from A:

```python
B.issuperset(A)
```

returns:

```text
True
```

Or:

```python
B >= A
```

---

# 29. Disjoint sets

Two sets are **disjoint** if they have no common elements.

Example:

```python
A = {1, 2, 3}
B = {4, 5, 6}
```

```python
A.isdisjoint(B)
```

returns:

```text
True
```

Because:

```python
A & B
```

is empty.

---

# 30. Important set methods

You should know these:

| Method                   | Purpose                          |
| ------------------------ | -------------------------------- |
| `add()`                  | Add one element                  |
| `update()`               | Add multiple elements            |
| `remove()`               | Remove element, error if missing |
| `discard()`              | Remove element safely            |
| `pop()`                  | Remove arbitrary element         |
| `clear()`                | Remove everything                |
| `union()`                | Combine sets                     |
| `intersection()`         | Common elements                  |
| `difference()`           | Elements only in first set       |
| `symmetric_difference()` | Elements in either, but not both |
| `issubset()`             | Check subset                     |
| `issuperset()`           | Check superset                   |
| `isdisjoint()`           | Check no overlap                 |

---

# 31. Set operators

Python gives you shortcuts:

| Operation            | Method                    | Operator |
| -------------------- | ------------------------- | -------- |
| Union                | `.union()`                | `\|`     |
| Intersection         | `.intersection()`         | `&`      |
| Difference           | `.difference()`           | `-`      |
| Symmetric difference | `.symmetric_difference()` | `^`      |

Example:

```python
A = {1, 2, 3}
B = {2, 3, 4}

A | B
A & B
A - B
A ^ B
```

These operators are worth memorizing.

---

# 32. Sets and loops

You can iterate through a set:

```python
fruits = {"apple", "banana", "mango"}

for fruit in fruits:
    print(fruit)
```

But remember:

> Don't rely on the order.

If you need a particular order, use a list or explicitly sort:

```python
for fruit in sorted(fruits):
    print(fruit)
```

---

# 33. Set comprehension

Just like list comprehensions, Python supports **set comprehensions**.

Example:

```python
numbers = [1, 2, 3, 4, 5]

squares = {number ** 2 for number in numbers}

print(squares)
```

Result:

```text
{1, 4, 9, 16, 25}
```

Notice:

```python
[...]
```

creates a list.

```python
{...}
```

creates a set when it contains a comprehension expression.

---

# 34. Example: unique squared values

Suppose:

```python
numbers = [1, 2, 2, 3, 3, 4]
```

You want unique squares.

```python
squares = {x ** 2 for x in numbers}
```

Result:

```text
{1, 4, 9, 16}
```

This is a very nice example of why sets and comprehensions work well together.

---

# 35. Sets are mutable

You can modify a normal set:

```python
numbers = {1, 2, 3}

numbers.add(4)
```

Now:

```text
{1, 2, 3, 4}
```

This means sets are **mutable**.

But there is another type:

# `frozenset`

A `frozenset` is an immutable set.

```python
numbers = frozenset([1, 2, 3])
```

You cannot:

```python
numbers.add(4)
```

because it cannot be changed.

---

# 36. Why would we need `frozenset`?

Because sometimes you need a set that itself can be used as an element of another set or as a dictionary key.

Normal sets cannot be dictionary keys because they're mutable.

For now, remember:

```text
set
↓
mutable


frozenset
↓
immutable
```

---

# 37. What can a set contain?

A set can contain **hashable** objects.

You can have:

```python
numbers = {1, 2, 3}
```

```python
names = {"Ali", "Ahmed"}
```

You can have tuples:

```python
points = {(1, 2), (3, 4)}
```

But you cannot directly put a list inside a set:

```python
my_set = {[1, 2], [3, 4]}
```

This causes an error because lists are mutable and therefore unhashable.

---

# 38. Set vs List vs Tuple vs Dictionary

This is an important Python foundation.

| Feature      | List       | Tuple            | Set                 | Dictionary        |
| ------------ | ---------- | ---------------- | ------------------- | ----------------- |
| Syntax       | `[]`       | `()`             | `{}`                | `{key: value}`    |
| Ordered      | Yes        | Yes              | Don't rely on order | Yes*              |
| Duplicates   | Yes        | Yes              | **No**              | Keys: No          |
| Indexing     | Yes        | Yes              | No                  | By key            |
| Mutable      | Yes        | No               | Yes                 | Yes               |
| Main purpose | Collection | Fixed collection | **Unique values**   | Key-value mapping |

* Python dictionaries preserve insertion order in modern Python.

---

# 39. When should you use a Set?

Use a set when your problem is about:

### 1. Uniqueness

```python
unique_items = set(items)
```

### 2. Membership

```python
if username in registered_users:
```

### 3. Comparing collections

```python
common = set_a & set_b
```

### 4. Removing duplicates

```python
unique = set(data)
```

### 5. Finding differences

```python
missing = expected - received
```

### 6. Fast membership checks

```python
if word in valid_words:
```

---

# 40. Real-world example — duplicate usernames

Imagine:

```python
usernames = [
    "ali",
    "ahmed",
    "ali",
    "sara",
    "ahmed"
]
```

Unique usernames:

```python
unique_usernames = set(usernames)
```

Now:

```text
{"ali", "ahmed", "sara"}
```

---

# 41. Real-world example — common skills

Suppose two developers have:

```python
developer1 = {"Python", "JavaScript", "React", "MongoDB"}

developer2 = {"Python", "Node.js", "MongoDB", "Docker"}
```

Common skills:

```python
common = developer1 & developer2
```

Result:

```text
{"Python", "MongoDB"}
```

Skills developer 1 has that developer 2 doesn't:

```python
developer1 - developer2
```

Result:

```text
{"JavaScript", "React"}
```

This is a perfect set problem.

---

# 42. Real-world example — permissions

Imagine:

```python
admin_permissions = {
    "read",
    "write",
    "delete",
    "update"
}

user_permissions = {
    "read",
    "update"
}
```

Check whether the user has everything required:

```python
required = {"read", "update"}

if required.issubset(user_permissions):
    print("Access granted")
```

This is useful in:

* authentication
* authorization
* backend APIs
* role-based access control

---

# 43. Real-world example — finding missing data

Suppose you expect:

```python
expected = {1, 2, 3, 4, 5}
```

but received:

```python
received = {1, 2, 4}
```

Missing:

```python
missing = expected - received
```

Result:

```text
{3, 5}
```

Very useful for:

* data validation
* ML datasets
* database records
* API responses
* file processing

---

# 44. A very important performance concept

You previously asked about **Big O** and why dictionaries are fast.

Sets are closely related.

For a set, membership checking:

```python
x in my_set
```

is **average-case O(1)**.

That means Python can generally determine whether an item exists without scanning every element.

Compare a list:

```python
x in my_list
```

which is generally **O(n)** in the worst/typical linear-search sense.

So:

```text
LIST
x in list
   ↓
Potentially check many items
   ↓
O(n)


SET
x in set
   ↓
Hash-based lookup
   ↓
Average O(1)
```

This is one of the most important reasons sets exist.

---

# 45. Example where Set is much better

Suppose you have:

```python
blocked_users = [
    "ali",
    "ahmed",
    "sara",
    ...
]
```

and millions of membership checks:

```python
if username in blocked_users:
```

A set is usually a much better data structure:

```python
blocked_users = {
    "ali",
    "ahmed",
    "sara",
    ...
}
```

Then:

```python
if username in blocked_users:
    print("Blocked")
```

The membership lookup is designed to be very efficient.

---

# 46. One important warning

Don't use a set when **order matters**.

If you need:

```text
1st
2nd
3rd
4th
```

use:

```python
list
```

If you need:

```text
unique values
fast membership
set operations
```

use:

```python
set
```

---

# 47. Mental model

Think of four containers:

```text
LIST
┌─────────────────────────┐
│ Ali │ Ali │ Sara │ John │
└─────────────────────────┘
Order + duplicates


TUPLE
┌─────────────────────────┐
│ Ali │ Sara │ John       │
└─────────────────────────┘
Order + immutable


SET
┌─────────────────────────┐
│ Ali │ Sara │ John       │
└─────────────────────────┘
Unique + fast membership


DICTIONARY
┌─────────────────────────────┐
│ name → Ali                  │
│ age  → 22                   │
│ grade → A                   │
└─────────────────────────────┘
Key → Value
```

---

# 48. What you should memorize

At this stage, make sure you know these:

```python
# Create
numbers = {1, 2, 3}

# Empty set
numbers = set()

# Add
numbers.add(4)

# Multiple
numbers.update([5, 6])

# Remove
numbers.remove(6)

# Safe remove
numbers.discard(100)

# Membership
3 in numbers

# Union
A | B

# Intersection
A & B

# Difference
A - B

# Symmetric difference
A ^ B

# Subset
A <= B

# Superset
A >= B
```

---

# 49. The big picture

You've now covered:

```text
Python Collections
        │
        ├── List
        │    ├── Ordered
        │    ├── Mutable
        │    └── Duplicates allowed
        │
        ├── Tuple
        │    ├── Ordered
        │    ├── Immutable
        │    └── Duplicates allowed
        │
        ├── Set
        │    ├── Unique
        │    ├── Mutable
        │    ├── Fast membership
        │    └── Mathematical operations
        │
        └── Dictionary
             ├── Key → Value
             ├── Mutable
             └── Fast key lookup
```

### The one-line rule:

> **List = collection of items, Tuple = fixed collection, Set = unique items, Dictionary = key-value relationships.**

Since you're progressing through Python fundamentals, the natural next step after sets is **Dictionaries**—especially because sets and dictionaries are closely related internally through **hashing**, which also connects directly to the Big-O discussion you had earlier.
