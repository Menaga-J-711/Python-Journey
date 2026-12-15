# 🚀 Day 11 — Sets

Today I learned about **Sets** in Python and how they can be used to store unique values and perform set operations.

---

## 🎯 1. Must Know

### 🔹 What is a Set?

A set is a Python collection used to store **unique values**.

One important feature of sets is that **duplicates are automatically removed**.

---

### 🔹 Creating a Set

I practiced creating sets and storing multiple values inside them.

Example:

```python
subjects = {"Python", "Java", "SQL", "Linux"}
```

---

### 🔹 Duplicates Are Automatically Removed

Sets do not keep duplicate values.

```python
numbers = {1, 2, 2, 3, 3}
```

The duplicate values are automatically removed.

---

### 🔹 Adding and Removing Elements

I learned:

```text
add()
remove()
```

These methods can be used to add and remove elements from a set.

---

### 🔹 Membership Checking

I practiced:

```text
in
not in
```

These can be used to check whether an element exists in a set.

Example:

```python
if "Python" in subjects:
    print("Python is selected")
```

---

## 🔄 2. Set Operations

### 🔹 Union

Union combines the elements from two sets.

```text
Set A ∪ Set B
```

It gives the elements present in either set.

---

### 🔹 Intersection

Intersection finds the elements that are common between two sets.

```text
Set A ∩ Set B
```

---

### 🔹 Difference

Difference finds the elements that are present in one set but not in the other.

```text
Set A - Set B
```

---

### 🔹 Basic Looping

I also practiced looping through a set to access its elements.

```python
for subject in subjects:
    print(subject)
```

---

## 🟡 3. Just Understand / Read

The following concepts were introduced for basic understanding:

- [x] `discard()`
- [x] `pop()`
- [x] `clear()`
- [x] Symmetric difference
- [x] Other advanced set methods

These concepts were mainly studied to understand what they do rather than focusing deeply on them.

---

## 🛠️ 4. Mini Project — Common Subjects Finder

### 📌 Objective

Use sets to find the common subjects selected by two students.

### 👨‍🎓 Student A

```text
Python
Java
SQL
Linux
```

### 👩‍🎓 Student B

```text
Python
SQL
HTML
CSS
```

### 🔄 Program Flow

```text
Student A Subjects
        ↓
      Set A

Student B Subjects
        ↓
      Set B
        ↓
   Set Operations
        ↓
Common Subjects
```

### 🎯 Goal

Use **set intersection** to find the subjects that both students have selected.

The project also helps practice:

- Creating sets
- Removing duplicates
- Set operations
- Intersection
- Basic set problem solving

---

## 📂 5. Day 11 Folder

```text
Day -11/
│
├── set_practice.py
├── Common_Subjects_Finder.py
└── README.md
```

---

## 🎯 What I Practiced Today

- [x] Understanding Sets
- [x] Creating Sets
- [x] Removing duplicate values automatically
- [x] `add()`
- [x] `remove()`
- [x] `in` / `not in`
- [x] Union
- [x] Intersection
- [x] Difference
- [x] Basic looping
- [x] Understanding `discard()`
- [x] Understanding `pop()`
- [x] Understanding `clear()`
- [x] Symmetric difference
- [x] Common Subjects Finder

---

## 🧠 Learning Approach

> **Learn the concept → Understand unique values → Practice set operations → Apply the logic → Build a mini project**

Today I focused on understanding how **Sets store unique values** and how set operations can be used to compare and analyze collections.

---

## 📌 Day 11 Progress

| Category | Status |
|---|---|
| 📚 Set Basics | ✅ Completed |
| ➕ Add & Remove | ✅ Completed |
| 🔍 Membership Checking | ✅ Completed |
| 🔄 Set Operations | ✅ Completed |
| 🟡 Advanced Concepts | ✅ Read & Understood |
| 🛠️ Common Subjects Finder | ✅ Completed |
| 🚀 Day 11 | ✅ DONE |

---

### 🏁 Day 11 Completed Successfully!

Another step forward in my **Python Journey**. 🐍🚀