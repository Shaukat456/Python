# Python `while` Loop — From Zero to Advanced

A **`while` loop** is used when you want Python to **keep repeating some code as long as a condition is `True`**.

The easiest way to remember it:

> **`while` = “Jab tak ye condition true hai, kaam karte raho.”**

---

# 1. First understand the problem loops solve

Suppose you want to print:

```text
Hello
Hello
Hello
Hello
Hello
```

Without a loop:

```python
print("Hello")
print("Hello")
print("Hello")
print("Hello")
print("Hello")
```

This becomes annoying when you need 100 or 1000 repetitions.

With a loop:

```python
for i in range(5):
    print("Hello")
```

A loop allows us to say:

> "Repeat this operation."

There are two major types you'll use in Python:

```text
for loop
   ↓
Repeat over a known sequence/range

while loop
   ↓
Repeat while a condition remains True
```

---

# 2. Basic syntax of `while`

```python
while condition:
    # code
```

For example:

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

Output:

```text
1
2
3
4
5
```

Let's understand exactly what happened.

### Step 1

```python
count = 1
```

We start with:

```text
count = 1
```

### Step 2

Python checks:

```python
count <= 5
```

which is:

```text
1 <= 5
```

`True`.

So Python executes:

```python
print(count)
```

Output:

```text
1
```

Then:

```python
count += 1
```

means:

```python
count = count + 1
```

Now:

```text
count = 2
```

---

### Step 3

Python checks again:

```text
2 <= 5 → True
```

Prints `2`.

Then:

```text
count = 3
```

This continues:

```text
1 → True → print
2 → True → print
3 → True → print
4 → True → print
5 → True → print
6 → False → STOP
```

So the important idea is:

```text
CHECK CONDITION
      ↓
   True?
   /   \
 Yes    No
  ↓      ↓
RUN    STOP
CODE
  ↓
UPDATE
  ↓
CHECK AGAIN
```

---

# 3. The most important rule

A `while` loop has three important parts:

```python
initialization

while condition:
    work
    update
```

For example:

```python
count = 1              # initialization

while count <= 5:      # condition
    print(count)       # work
    count += 1         # update
```

Think:

> **Start → Check → Work → Update → Check → Work → Update → ...**

---

# 4. Why do we need the update?

Consider:

```python
count = 1

while count <= 5:
    print(count)
```

What's wrong?

`count` never changes.

So Python sees:

```text
count = 1
1 <= 5 → True
print 1

1 <= 5 → True
print 1

1 <= 5 → True
print 1

...
```

Forever.

This is called an:

# Infinite Loop

```python
while True:
    print("Hello")
```

This literally means:

> Keep going forever.

You need some way to eventually make the condition `False`.

For example:

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

---

# 5. `while` with user input

This is where `while` becomes extremely useful.

Suppose we want to keep asking the user for a password until they enter the correct one.

```python
password = ""

while password != "python123":
    password = input("Enter password: ")

print("Access granted!")
```

The logic is:

```text
Ask password
     ↓
Correct?
  /     \
No       Yes
↓         ↓
Ask      Stop
again
```

Example:

```text
Enter password: hello
Enter password: abc
Enter password: test
Enter password: python123

Access granted!
```

Notice something important:

We **don't know beforehand how many attempts** the user will need.

Maybe:

```text
1 attempt
```

Maybe:

```text
5 attempts
```

Maybe:

```text
100 attempts
```

That's a perfect situation for `while`.

---

# 6. `while` vs `for`

This is one of the most important things to understand.

## `for`

Usually use `for` when you know **what you're iterating over**.

Example:

```python
for number in [10, 20, 30, 40]:
    print(number)
```

You're saying:

> "Go through these items."

Another:

```python
for i in range(10):
    print(i)
```

You're saying:

> "Repeat 10 times."

---

## `while`

Use `while` when repetition depends on a **condition**, especially when you don't know how many iterations will be required.

```python
password = ""

while password != "1234":
    password = input("Password: ")
```

You're saying:

> "Keep going until the password becomes `1234`."

---

# 7. A very useful comparison

Imagine a teacher says:

### Situation A

> "Run 10 laps."

You know the number:

```text
10 laps
```

Use:

```python
for lap in range(10):
    print("Running lap")
```

---

### Situation B

Teacher says:

> "Keep running until I say stop."

You don't know how many laps.

Use:

```python
while not_stop:
    run()
```

That's the fundamental difference.

---

# 8. Real-world analogy

Imagine you're filling a water tank.

You don't necessarily care how many seconds the pump needs.

You care about:

> "Keep filling while the tank isn't full."

Conceptually:

```python
while tank_is_not_full:
    fill_water()
```

Another example:

### Car

```python
while fuel_available:
    drive()
```

### Game

```python
while game_is_running:
    play()
```

### Login

```python
while not_authenticated:
    ask_for_login()
```

### Download

```python
while file_not_complete:
    download_chunk()
```

### Server

```python
while server_is_running:
    handle_requests()
```

These are naturally **condition-driven** problems.

---

# 9. `while` with a counter

A common pattern:

```python
i = 0

while i < 5:
    print(i)
    i += 1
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

```python
i += 1
```

This is extremely common.

You can also go backwards:

```python
i = 5

while i > 0:
    print(i)
    i -= 1
```

Output:

```text
5
4
3
2
1
```

---

# 10. `while` with multiple conditions

You can use:

```python
and
or
not
```

Example:

```python
age = 20
has_ticket = True

while age >= 18 and has_ticket:
    print("You can enter")
    break
```

Another:

```python
while username == "" or password == "":
    print("Please provide both")
    break
```

---

# 11. `break`

`break` means:

> **Immediately stop the loop.**

Example:

```python
while True:
    number = int(input("Enter number: "))

    if number == 0:
        break

    print(number)
```

Suppose the user enters:

```text
5
8
12
3
0
```

Output:

```text
5
8
12
3
```

When:

```python
number == 0
```

becomes true:

```python
break
```

stops the loop.

---

# 12. Why use `while True`?

You'll see this pattern a lot in real Python programs:

```python
while True:
    # do something

    if some_condition:
        break
```

Example:

```python
while True:
    command = input("Enter command: ")

    if command == "exit":
        break

    print("You entered:", command)
```

This is essentially:

> "Keep running until the user tells me to stop."

This pattern is extremely common for:

* CLI applications
* menus
* games
* interactive programs
* servers
* input systems

---

# 13. `continue`

`continue` means:

> Skip the rest of the current iteration and start the next iteration.

Example:

```python
number = 0

while number < 10:
    number += 1

    if number % 2 == 0:
        continue

    print(number)
```

Output:

```text
1
3
5
7
9
```

When the number is even:

```python
continue
```

causes Python to jump back to the loop condition.

---

# 14. `break` vs `continue`

Very important:

```text
break
 ↓
STOP THE ENTIRE LOOP


continue
 ↓
SKIP CURRENT ITERATION
 ↓
GO TO NEXT ITERATION
```

Example:

```python
while condition:

    if something:
        break

    if something_else:
        continue

    print("Hello")
```

---

# 15. `while` with input validation

This is one of the best real-world use cases.

Suppose we only want a number between 1 and 10.

```python
number = int(input("Enter number 1-10: "))

while number < 1 or number > 10:
    print("Invalid number!")
    number = int(input("Enter number 1-10: "))

print("Valid number:", number)
```

Example:

```text
Enter number 1-10: 50
Invalid number!

Enter number 1-10: -3
Invalid number!

Enter number 1-10: 7

Valid number: 7
```

This is much more natural with `while` than with `for`.

---

# 16. Menu systems

A very common programming pattern:

```python
while True:

    print("1. Add")
    print("2. Delete")
    print("3. View")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        print("Adding...")

    elif choice == "2":
        print("Deleting...")

    elif choice == "3":
        print("Viewing...")

    elif choice == "4":
        break

    else:
        print("Invalid choice")
```

This is basically the structure behind many CLI applications.

---

# 17. Example: simple ATM

```python
balance = 10000

while True:

    print("\n1. Check Balance")
    print("2. Withdraw")
    print("3. Deposit")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amount = int(input("Enter amount: "))

        if amount <= balance:
            balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")

    elif choice == "3":
        amount = int(input("Enter amount: "))
        balance += amount
        print("Deposit successful")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
```

Here the loop doesn't have a predetermined number of iterations.

The user decides when it ends.

---

# 18. Nested `while` loops

You can put one loop inside another.

```python
i = 1

while i <= 3:

    j = 1

    while j <= 3:
        print(i, j)
        j += 1

    i += 1
```

Output:

```text
1 1
1 2
1 3
2 1
2 2
2 3
3 1
3 2
3 3
```

This is useful for things like:

* grids
* matrices
* games
* simulations
* combinations

Although for many such tasks, `for` loops are cleaner.

---

# 19. `while` with lists

You can use `while` to process a list:

```python
numbers = [10, 20, 30, 40]

i = 0

while i < len(numbers):
    print(numbers[i])
    i += 1
```

Output:

```text
10
20
30
40
```

But notice:

This is usually better written as:

```python
for number in numbers:
    print(number)
```

Why?

Because you're simply iterating through a collection.

So:

> **Don't automatically use `while` just because you can.**

Use the loop that best expresses the logic.

---

# 20. When `for` is clearly better

Suppose:

```python
students = ["Ali", "Ahmed", "Sara", "John"]

for student in students:
    print(student)
```

This is clean.

Using `while`:

```python
students = ["Ali", "Ahmed", "Sara", "John"]

i = 0

while i < len(students):
    print(students[i])
    i += 1
```

It works, but it's unnecessarily complicated.

So:

### Iterating through a collection

Prefer:

```python
for
```

---

# 21. When `while` is clearly better

Suppose:

```python
while connection_is_alive:
    receive_data()
```

You don't know how many messages you'll receive.

Or:

```python
while user_has_not_finished:
    ask_for_input()
```

Or:

```python
while balance > 0:
    spend_money()
```

These are naturally:

```text
condition → continue
```

So use:

```python
while
```

---

# 22. The biggest mental distinction

Don't think:

> "`for` means counting and `while` means conditions."

That's a useful beginner shortcut, but not completely accurate.

Instead think:

### `for`

> **Iterate over something.**

Example:

```python
for item in collection:
```

or:

```python
for i in range(10):
```

### `while`

> **Continue until a condition changes.**

Example:

```python
while user_is_logged_in:
```

That's the deeper distinction.

---

# 23. `while` loop with `else`

Python has a slightly interesting feature:

```python
while condition:
    ...
else:
    ...
```

Example:

```python
number = 1

while number <= 5:
    print(number)
    number += 1

else:
    print("Loop finished")
```

Output:

```text
1
2
3
4
5
Loop finished
```

The `else` executes when the loop finishes **normally**.

But:

```python
number = 1

while number <= 5:

    if number == 3:
        break

    print(number)
    number += 1

else:
    print("Loop finished")
```

Output:

```text
1
2
```

The `else` doesn't execute because the loop was terminated using `break`.

This feature is less commonly used, so don't worry about memorizing it immediately.

---

# 24. Common mistakes

## Mistake 1 — Forgetting the update

Bad:

```python
i = 1

while i <= 10:
    print(i)
```

Infinite loop.

Correct:

```python
i = 1

while i <= 10:
    print(i)
    i += 1
```

---

## Mistake 2 — Updating in the wrong direction

```python
i = 10

while i > 0:
    print(i)
    i += 1
```

Problem:

```text
10
11
12
13
...
```

`i > 0` will always remain true.

You need:

```python
i -= 1
```

---

## Mistake 3 — Wrong condition

```python
i = 1

while i >= 10:
    print(i)
    i += 1
```

The loop doesn't even start because:

```text
1 >= 10
```

is already `False`.

---

# 25. A useful debugging technique

When you're confused about a `while` loop, manually create a table.

For:

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

Think:

| Iteration | `i` | `i <= 5` | Action  |
| --------- | --: | -------- | ------- |
| 1         |   1 | True     | print 1 |
| 2         |   2 | True     | print 2 |
| 3         |   3 | True     | print 3 |
| 4         |   4 | True     | print 4 |
| 5         |   5 | True     | print 5 |
| 6         |   6 | False    | stop    |

This technique is excellent for learning loops.

---

# 26. Real-world use cases

You will encounter `while` in many areas of programming.

### 1. User input

```python
while input_is_invalid:
    ask_again()
```

### 2. Authentication

```python
while not_logged_in:
    login()
```

### 3. Game loop

```python
while game_running:
    update_game()
    render_game()
```

### 4. Server

Conceptually:

```python
while server_running:
    request = receive_request()
    process(request)
```

### 5. Reading data

```python
while data_available:
    read_data()
```

### 6. Simulations

```python
while time < simulation_end:
    update_system()
    time += dt
```

This last one is particularly relevant to physics/scientific programming.

For example, numerical simulation:

```python
t = 0
dt = 0.01

while t < 10:
    position = calculate_position(t)

    print(t, position)

    t += dt
```

You're effectively saying:

> Simulate the system until `t = 10`.

---

# 27. `while` in scientific computing

Since you're learning physics/programming, this pattern is important.

Suppose you're solving something iteratively.

You might have:

```python
error = 100

while error > 0.001:

    calculate_next_value()

    error = calculate_error()
```

You **don't know beforehand** how many iterations are necessary.

Maybe it converges in:

```text
20 iterations
```

or:

```text
500 iterations
```

or:

```text
10,000 iterations
```

The stopping condition is:

```python
error <= 0.001
```

This is a classic use of `while`.

---

# 28. `while` for convergence

For example:

```python
x = 1.0
error = 1.0

while error > 0.0001:

    new_x = calculate(x)

    error = abs(new_x - x)

    x = new_x
```

This idea appears frequently in:

* numerical methods
* optimization
* simulations
* machine learning algorithms
* physics calculations
* iterative solvers

---

# 29. `while` vs `for` — decision guide

When deciding, ask:

### Question 1

**Am I going through a collection?**

```python
students
numbers
files
characters
rows
```

Usually:

```python
for
```

---

### Question 2

**Do I know how many iterations I need?**

For example:

```text
10 times
100 times
5 iterations
```

Usually:

```python
for
```

---

### Question 3

**Do I continue until some condition changes?**

For example:

```text
until password is correct
until user exits
until convergence
until file is finished
until game ends
```

Usually:

```python
while
```

---

# 30. Quick comparison

| Situation                               | Better choice |
| --------------------------------------- | ------------- |
| Print numbers 1–100                     | `for`         |
| Process every item in a list            | `for`         |
| Process every character in a string     | `for`         |
| Repeat exactly 10 times                 | `for`         |
| Ask until valid input                   | `while`       |
| Login until successful                  | `while`       |
| Game until game over                    | `while`       |
| Simulation until `t = 10`               | `while`       |
| Iterative calculation until convergence | `while`       |
| Server running until shutdown           | `while`       |
| Menu until user chooses Exit            | `while`       |

---

# 31. A very important pattern to memorize

### Pattern 1 — Counter

```python
i = 0

while i < n:
    # work
    i += 1
```

---

### Pattern 2 — Input validation

```python
value = get_input()

while not_valid(value):
    value = get_input()
```

---

### Pattern 3 — Keep running until exit

```python
while True:

    # do something

    if exit_condition:
        break
```

---

### Pattern 4 — Convergence

```python
error = initial_error

while error > tolerance:

    # calculate next approximation

    error = calculate_error()
```

These four patterns cover a **huge portion of real `while` loop usage**.

---

# 32. Mini challenge

Try to predict the output before running these.

### Challenge 1

```python
x = 1

while x <= 5:
    print(x)
    x += 2
```

### Challenge 2

```python
x = 10

while x > 0:
    print(x)
    x -= 3
```

### Challenge 3

```python
x = 1

while x < 10:
    if x == 5:
        break

    print(x)
    x += 1
```

### Challenge 4

Write a program that keeps asking:

```text
Enter your age:
```

until the user enters an age between `1` and `100`.

---

# The mental model to remember

If you remember only one thing, remember this:

```text
             WHILE LOOP
                 │
                 ↓
        Is condition True?
             /       \
           YES        NO
            ↓          ↓
        Run code      STOP
            ↓
         Update
            ↓
       Check again
```

And the most important distinction:

```text
FOR
│
└── "Go through these things / repeat this known number of times."


WHILE
│
└── "Keep doing this as long as this condition is true."
```
---
