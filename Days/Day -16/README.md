# 🚀 Day 16 — File Handling 📁

Today I learned how Python can **create, read, write, and update files**.

File handling is useful when data needs to be stored permanently instead of keeping it only while the program is running.

---

## 🎯 1. MUST KNOW

### 🔹 What is File Handling?

File handling is the process of working with files using Python.

It allows a program to:

- Create files
- Read data from files
- Write data to files
- Append new data
- Store information for later use

---

### 🔹 `open()`

I learned how to open a file using Python's `open()` function.

```python
file = open("student.txt", "r")
```

---

### 🔹 File Modes

I learned the basic file modes:

| Mode | Purpose |
|---|---|
| `r` | Read |
| `w` | Write |
| `a` | Append |

Understanding the difference between these modes was an important part of today's learning.

---

### 🔹 Reading a File

I practiced reading existing content from a file.

```python
file = open("student.txt", "r")
```

---

### 🔹 Writing to a File

I practiced writing content into a file.

```python
file = open("student.txt", "w")
```

---

### 🔹 Appending to a File

I learned how to add new content without replacing the existing content.

```python
file = open("student.txt", "a")
```

---

### 🔹 `close()`

I learned that an opened file should be closed after completing the required operation.

```python
file.close()
```

---

### ⭐ `with open()` — Important

I practiced using `with open()` to work with files.

```python
with open("student.txt", "r") as file:
    data = file.read()
```

Using `with open()` helps manage the file properly without needing to manually call `close()` afterward.

---

### 🔹 Reading Methods

I practiced:

```text
read()
readline()
readlines()
```

| Method | Purpose |
|---|---|
| `read()` | Reads the file content |
| `readline()` | Reads one line |
| `readlines()` | Reads multiple lines |

---

## 🟡 2. Just Understand

These concepts were introduced for basic understanding:

- [x] `x` mode
- [x] Binary files
- [x] `seek()`
- [x] `tell()`

> These are not the main focus yet. I only focused on understanding what they are and their basic purpose.

---

## 🛠️ 3. Practice

I practiced the following file-handling tasks:

- [x] Create a text file
- [x] Write text into it
- [x] Read the file
- [x] Append new content
- [x] Count lines
- [x] Count words
- [x] Search for a word

These exercises helped me understand how Python programs can work with real files and stored data.

---

## 🛠️ 4. Mini Project — Student Records File

### 📌 Objective

Create a simple program that takes student details and stores them in a `.txt` file.

### 📥 Input

```text
Enter student name:
Enter mark:
```

The entered student details are then stored in a text file.

---

## 🔄 Program Flow

```text
Enter Student Details
        ↓
Student Name + Mark
        ↓
Write to .txt File
        ↓
Save Student Record
        ↓
Read Saved Records
        ↓
Display Records
```

---

## 📋 Example

### Input

```text
Enter student name: Arun
Enter mark: 85
```

### Saved Record

```text
Name: Arun
Mark: 85
```

### Display Records

```text
Student Records
----------------
Name: Arun
Mark: 85
```

The project demonstrates how file handling can be used to **store and retrieve student information**.

---

## 🧠 5. Concepts Applied

| Concept | Usage |
|---|---|
| `open()` | Open a file |
| `w` | Write student records |
| `a` | Add new student records |
| `r` | Read saved records |
| `read()` | Read file content |
| `readline()` | Read a line |
| `readlines()` | Read multiple lines |
| `with open()` | Manage files safely |
| `close()` | Close an opened file |

---

## 📂 Day 16 Folder

```text
Day -16/
│
├── file_practice.py
├── Student_Records.py
└── README.md
```

---

## 🎯 What I Practiced Today

- [x] Understanding File Handling
- [x] `open()`
- [x] File modes: `r`, `w`, `a`
- [x] Reading files
- [x] Writing files
- [x] Appending to files
- [x] `close()`
- [x] `with open()`
- [x] `read()`
- [x] `readline()`
- [x] `readlines()`
- [x] Counting lines
- [x] Counting words
- [x] Searching for a word
- [x] Storing student records in a file

---

## 🧠 Learning Approach

> **Learn the concept → Open the file → Read / Write / Append → Practice → Store real data → Build a mini project**

Today I focused on understanding how Python can work with **external files** and how file handling can be used to store information permanently.

---

## 📌 Day 16 Progress

| Category | Status |
|---|---|
| 📚 File Handling Basics | ✅ Completed |
| 📖 Reading & Writing | ✅ Completed |
| ➕ Appending | ✅ Completed |
| ⭐ `with open()` | ✅ Completed |
| 🧠 File Practice | ✅ Completed |
| 🛠️ Student Records File | ✅ Completed |
| 🚀 Day 16 | ✅ DONE |

---

### 🏁 Day 16 Completed Successfully!

Another step forward in my **Python Journey**. 🐍📁🚀

> **Learn → Practice → Store → Read → Build**