# 🚀 Day 9 — Lists

### 🎯 Goal

Today I learned how to store **multiple values in a single variable** and work with them using Python Lists.

For example:

```python
fruits = ["apple", "banana", "orange"]
```

Instead of creating separate variables:

```python
fruit1 = "apple"
fruit2 = "banana"
fruit3 = "orange"
```

Lists allow multiple values to be stored together.

---

## 📚 1. GFG — Learn These Concepts

### 🔹 A. Creating Lists

I learned:

- [x] What is a list?
- [x] Creating a list
- [x] Empty list
- [x] Lists containing different data types
- [x] Duplicate values
- [x] List length using `len()`

---

### 🔹 B. List Indexing

I learned how list elements are accessed using their index.

```text
apple   banana   orange
  0        1        2
 -3       -2       -1
```

Example:

```python
fruits = ["apple", "banana", "orange"]

print(fruits[0])
print(fruits[-1])
```

I practiced both **positive indexing** and **negative indexing**.

---

### 🔹 C. List Slicing

I learned how to extract a part of a list using slicing.

```text
list[start:stop]
list[start:stop:step]
```

Example:

```python
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])
```

---

### 🔹 D. Changing List Elements

Unlike strings, **lists are mutable**.

I learned how to:

- Change an element
- Add an element
- Remove an element

Example:

```python
fruits[1] = "mango"
```

---

### 🔹 E. Adding Elements

I practiced:

```text
append()
insert()
extend()
```

I also focused on understanding the difference between these methods.

---

### 🔹 F. Removing Elements

I learned:

```text
remove()
pop()
del
clear()
```

The focus was on understanding **which method removes what** instead of simply memorizing the methods.

---

### 🔹 G. List Methods

I practiced:

```text
sort()
reverse()
count()
index()
copy()
```

I also practiced:

```text
in
not in
```

Example:

```python
if "apple" in fruits:
    print("Apple is available")
```

---

## 🧠 2. Lists + Loops

I combined my **Day 6 loop knowledge** with lists.

Example:

```python
fruits = ["apple", "banana", "orange"]

for fruit in fruits:
    print(fruit)
```

I also practiced using lists and loops for:

- Finding the sum of list numbers
- Finding the largest number
- Finding the smallest number
- Counting elements
- Searching for an element

---

## 🛠️ 3. Practice Programs

- [x] Create and print a list
- [x] Access elements using positive indexing
- [x] Access elements using negative indexing
- [x] Slice a list
- [x] Update list elements
- [x] Add elements using `append()`
- [x] Add elements using `insert()`
- [x] Combine lists using `extend()`
- [x] Remove elements
- [x] Sort a list
- [x] Reverse a list
- [x] Find largest number
- [x] Find smallest number
- [x] Find sum of numbers
- [x] Search for an element
- [x] Count occurrences

---

## 🛠️ 4. Mini Project — Student Marks Analyzer

### 📌 Objective

Build a small program using a list to store and analyze student marks.

### 📥 Example Input

```text
Enter 5 marks:
85
72
91
68
79
```

Store the marks:

```python
marks = [85, 72, 91, 68, 79]
```

### 📤 Expected Output

```text
Marks: [85, 72, 91, 68, 79]
Total: 395
Average: 79.0
Highest: 91
Lowest: 68
```

### 🔗 Concepts Combined

```text
input()
   ↓
list
   ↓
loop
   ↓
conditions
   ↓
list methods
   ↓
functions
   ↓
output
```

This mini project helped me combine concepts learned from previous days with **Python Lists**.

---

## 📂 5. Day 9 Folder

```text
Day -09/
│
├── list_practice.py
├── Student_Marks_Analyzer.py
└── README.md
```

---

## 🎯 What I Practiced Today

- [x] Creating lists
- [x] List indexing
- [x] Negative indexing
- [x] List slicing
- [x] List mutability
- [x] Adding elements
- [x] Removing elements
- [x] List methods
- [x] Membership using `in` / `not in`
- [x] Lists with loops
- [x] List problem solving
- [x] Student Marks Analyzer

---

## 🧠 Learning Approach

> **Learn the concept → Understand the list → Practice operations → Combine with loops → Build a mini project**

Today I focused on understanding how Python Lists can store and manage **multiple values** and how they can be combined with loops and other concepts to solve problems.

---

## 📌 Day 9 Progress

| Category | Status |
|---|---|
| 📚 List Concepts | ✅ Completed |
| 🔢 Indexing & Slicing | ✅ Completed |
| ➕ Adding & Removing | ✅ Completed |
| 🔄 Lists + Loops | ✅ Completed |
| 🧠 Problem Solving | ✅ Completed |
| 🛠️ Student Marks Analyzer | ✅ Completed |
| 🚀 Day 9 | ✅ DONE |

---

### 🏁 Day 9 Completed Successfully!

Another step forward in my **Python Journey**. 🐍🚀