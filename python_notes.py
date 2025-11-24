


import os
import time


import sys
from colorama import Fore, Style, init
init(autoreset=True)


  

def type_effect(text, delay=0.03):
    """Typing animation for cinematic effect"""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def center(text):
    """To center text according to terminal width"""
    width = os.get_terminal_size().columns
    return text.center(width)

def show_disclaimer():
    os.system('cls' if os.name == 'nt' else 'clear')

    # Title
    print("\n" * 2)
    type_effect(center("⚡⚠️   DISCLAIMER ⚠️ ⚡"), 0.03)
    print("\n" + center("=" * 60) + "\n")

    # Main lines
    type_effect(center("This Python Project Is Created For Educational Use Only."), 0.02)
    time.sleep(0.5)

    type_effect(center("All Concepts, Notes & Examples Are Written By:"), 0.02)
    time.sleep(0.7)

    # Author Name Highlight
    print()
    type_effect(center("✨  AKASH KR. MISHRA  ✨"), 0.05)
    time.sleep(1)

    print()
    type_effect(center("Unauthorized Copying, Sharing Or Misuse Is Strictly Prohibited."), 0.02)
    time.sleep(1)

    print("\n" + center("=" * 60) + "\n")

    # Motivational Boost (Energy Booster Line)
    type_effect(center("🔥 Get Ready. Your Learning Journey Starts Now! 🔥"), 0.04)
    print("\n")

    input(center("👉 Press ENTER To Continue... "))
    os.system('cls' if os.name == 'nt' else 'clear')

# ===== CALL THIS BEFORE YOUR MAIN CODE =====
show_disclaimer()

# ===== Your 3000+ line project continues below =====







# Your 3000+ line project starts here
# ------------------------------------
# thousands of lines...


# ===== Utility Functions =====
import os
import sys
import time
from colorama import init, Fore, Style

init(autoreset=True)


def clear_screen():
    """Clears console screen (Windows & Linux/Mac supported)."""
    os.system('cls' if os.name == 'nt' else 'clear')


def typing_effect(text, delay=0.02, color=Fore.WHITE):
    """Simulates a typing animation for any text."""
    for char in text:
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(delay)
    print(Style.RESET_ALL)


def loading_animation(message="Loading Section"):
    """Shows a simple animated loading screen."""
    clear_screen()
    banner = "=" * 60

    for i in range(4):  # runs 4 frames
        clear_screen()
        print(Fore.CYAN + banner)
        print(Fore.YELLOW + message.center(60))
        print(Fore.CYAN + banner)

        dots = "." * (i % 4)
        print(Fore.GREEN + f"\nPlease wait{dots}")
        time.sleep(0.4)

    clear_screen()


def show_section(title, content):
    """Shows a complete animated section with title and typing text."""
    loading_animation(f"Opening: {title}")

    banner = "=" * 60
    print(Fore.CYAN + banner)
    print(Fore.LIGHTYELLOW_EX + title.center(60))
    print(Fore.CYAN + banner + "\n")

    typing_effect(content, 0.01, Fore.WHITE)

    input(Fore.GREEN + "\nPress ENTER to return to the Main Menu...")
    clear_screen()

# ===== Section Functions =====
def intro_python():
    show_section("INTRODUCTION TO PYTHON", """
📘 Definition:
        Python is a high-level, interpreted, object-oriented,
        and dynamically typed programming language developed 
        by Guido van Rossum and first released in 1991. It emphasizes
        code readability, simplicity, and flexibility, allowing developers
        to write fewer lines of code compared to other programming languages.
                 
Example:
print("Hello, Python!")
""")
def Highlights():
    show_section("Highlights of Python","""
⚙️ Key Technical Highlights (for Interview Use):

🧠 Interpreted Language:  No need for compilation; executed line by line.
🧩 Object-Oriented:       Supports classes, inheritance, and encapsulation.
🏗️ Dynamic Typing:        Type checking happens at runtime, not at compile-time.
🧾 Cross-Platform:        Works on Windows, macOS, Linux, and more.
🧰 Rich Standard Library: Comes with powerful built-in modules for file handling,
                           math, OS, networking, and data structures.
🌐 Versatile Usage:       Used in web development (Django, Flask), data science
                          (Pandas, NumPy, Matplotlib), machine learning 
                          (TensorFlow, Scikit-learn), automation, and AI.

""")


def datatype():
    show_section("PYTHON DATATYPES", """
📘 Definition:
        In Python, data types represent the kind or category
        of data that a variable holds. They determine how data
        is stored in memory and what operations can be performed on it.
        Python is a dynamically typed language, meaning the interpreter
        automatically assigns the data type during runtime based on the value given.
                 
for Examples
                 1) # Different Data Types in Python
                    name = "Akash"         # str
                    age = 21               # int
                    height = 5.9           # float
                    is_student = True      # bool
                    skills = ["Python", "SQL", "Excel"]  # list
                    info = {"city": "Lucknow", "country": "India"}  # dict

                    print(type(name))
                    print(type(skills))
                    print(info["city"])
                 
                 # Output
                    <class 'str'>
                    <class 'list'>
                    Lucknow
            """)

def variables():
    show_section("VARIABLES IN PYTHON", """
📘 Definition:
        A variable in Python is a named memory location used
        to store data values. It acts as a container that holds
        information which can be used and modified throughout a program.
                        
        Unlike other languages, Python does not require explicit 
        declaration of variables — a variable is created automatically
        when a value is assigned.

Example:
name = "Akash"
age = 21
print(name, age)
""")

def strings():
    show_section("STRINGS", """
📘 Definition:
        In Python, a string is an immutable sequence of characters enclosed
        in single ('), double ("), or triple (""" """) quotes. 
        Strings are used to store textual data and can include letters, 
        numbers, symbols, and whitespace.

Example:
    # Single Quotes
    single_quote = 'Hello, I am Akash'
    print("Single-quoted string:", single_quote)

    # Double Quotes
    double_quote = "Python is awesome!"
    print("Double-quoted string:", double_quote)

    # Triple Quotes (multi-line string)
    triple_quote = '''This is a 
    multi-line string
    using triple quotes.'''
    print("Triple-quoted string:\n", triple_quote)

    # Combining all
    print("\nAll types in action:")
    combined = single_quote + " | " + double_quote + " | " + triple_quote.replace('\n', ' ')
    print(combined)

""")

def string_methods():
    show_section("STRING METHODS", """
1️⃣	upper()	            Converts all characters to uppercase	         "python".upper() → "PYTHON"
2️⃣	lower()	            Converts all characters to lowercase	         "Python".lower() → "python"
3️⃣	capitalize()	    Capitalizes the first character	                 "python programming".capitalize() → "Python programming"
4️⃣	title()	            Capitalizes first letter of every word	         "python programming".title() → "Python Programming"
5️⃣	strip()	            Removes leading and trailing whitespaces	     " hello ".strip() → "hello"
6️⃣	replace(old, new)	Replaces old substring with new	                 "I like Java".replace("Java", "Python") → "I like Python"
7️⃣	split(separator)	Splits string into a list	                     "Python,Java,C++".split(",") → ['Python','Java','C++']
8️⃣	join(iterable)	    Joins elements of a list/tuple into a string	 "-".join(["Python","Java","C++"]) → "Python-Java-C++"
9️⃣	find(substring)	    Returns index of first occurrence of substring	 "Python".find("th") → 2
🔟 count(substring)    Counts how many times substring appears	        "Python Python".count("Python") → 2

Using Code...
                    text = "  python programming  "

                    # 1️⃣ Uppercase
                    print(text.upper())   # '  PYTHON PROGRAMMING  '

                    # 2️⃣ Lowercase
                    print(text.lower())   # '  python programming  '

                    # 3️⃣ Capitalize
                    print(text.capitalize())  # '  python programming  ' (first char of first word after spaces)

                    # 4️⃣ Title
                    print(text.title())   # '  Python Programming  '

                    # 5️⃣ Strip
                    print(text.strip())   # 'python programming'

                    # 6️⃣ Replace
                    print(text.replace("python", "Python3"))  # '  Python3 programming  '

                    # 7️⃣ Split
                    words = text.strip().split()  # ['python', 'programming']
                    print(words)

                    # 8️⃣ Join
                    joined = "-".join(words)
                    print(joined)  # 'python-programming'

                    # 9️⃣ Find
                    print(text.find("programming"))  # 8

                    # 🔟 Count
                    print(text.count("python"))  # 1

""")

def lists():
    show_section("LISTS", """
📘 Definition:
        A list in Python is an ordered, mutable (changeable) collection of elements 
        that can store different data types such as integers, strings, floats, or even
        other lists. Lists are defined using square brackets [ ] and are one of Python’s
        most versatile data structures.
                 
                 ⚙️ 🔹 Key Features of Lists
| 🧠 **Feature**      | 💬 **Explanation**                          | 💡 **Example**                  |
| --------------------- | ------------------------------------------- | ------------------------------- |
| 🔢 **Ordered**       | Items have a definite index starting from 0  | `mylist[0]` gives first element |
| ♻️ **Mutable**       | Elements can be changed, added, or removed   | `mylist[2] = "new value"`       |
| ⚡ **Heterogeneous** | Can store different data types               | `[1, "Python", 3.5]`            |
| 📦 **Nested**        | Lists can contain other lists                | `[1, [2,3], 4]`                 |
| 🔄 **Dynamic**       | Size can grow or shrink as needed            | `append()` or `remove()`        |

                 💡 Interview Highlights

✅ Lists are mutable, unlike strings or tuples.
✅ Support indexing, slicing, iteration, and comprehension.
✅ Frequently used for data manipulation, storage, and looping.
✅ Lists are part of Python’s core data structures (with tuples, sets, and dictionaries).
                 
                 Using Codes

                 # Creating a list
fruits = ["apple", "banana", "cherry"]

# Accessing elements
print("First fruit:", fruits[0])

# Adding elements
fruits.append("mango")
print("After adding:", fruits)

# Removing elements
fruits.remove("banana")
print("After removing:", fruits)

# Slicing
print("First two fruits:", fruits[:2])

""")

def list_methods():
    show_section("LIST METHODS", """
| 🔢  | **Method**         | **Description**                                          | **Example**                        |
| --- | ------------------ | -------------------------------------------------------- | ---------------------------------- |
| 1️⃣ | `append(x)`         | Adds an element at the end                               | `fruits.append("mango")`           |
| 2️⃣ | `insert(i, x)`      | Inserts element `x` at position `i`                      | `fruits.insert(1, "kiwi")`         |
| 3️⃣ | `extend(iterable)`  | Adds multiple elements from another iterable             | `fruits.extend(["grape", "pear"])` |
| 4️⃣ | `remove(x)`         | Removes the first occurrence of `x`                      | `fruits.remove("apple")`           |
| 5️⃣ | `pop([i])`          | Removes and returns element at index `i` (default: last) | `fruits.pop()`                     |
| 6️⃣ | `sort()`            | Sorts list in ascending order                            | `numbers.sort()`                   |
| 7️⃣ | `reverse()`         | Reverses the elements of the list                        | `numbers.reverse()`                |
| 8️⃣ | `count(x)`          | Returns number of occurrences of `x`                     | `fruits.count("apple")`            |
| 9️⃣ | `index(x)`          | Returns the index of first occurrence of `x`             | `fruits.index("mango")`            |
| 🔟 | `clear()`           | Removes all items from the list                          | `fruits.clear()`                   |

Using codes
                 
                 # 🔹 Demonstrating 10 useful list methods
fruits = ["apple", "banana", "cherry"]
print("🍏 Original list:", fruits)

# 1️⃣ append() – Add element at end
fruits.append("mango")
print("1️⃣ After append:", fruits)

# 2️⃣ insert() – Insert element at specific index
fruits.insert(1, "kiwi")
print("2️⃣ After insert:", fruits)

# 3️⃣ extend() – Add multiple elements
fruits.extend(["grape", "pear"])
print("3️⃣ After extend:", fruits)

# 4️⃣ remove() – Remove first matching element
fruits.remove("banana")
print("4️⃣ After remove:", fruits)

# 5️⃣ pop() – Remove and return element (default: last)
popped_item = fruits.pop()
print("5️⃣ After pop:", fruits, "| 🍒 Popped:", popped_item)

# 6️⃣ sort() – Sort list in ascending order
fruits.sort()
print("6️⃣ After sort:", fruits)

# 7️⃣ reverse() – Reverse the list
fruits.reverse()
print("7️⃣ After reverse:", fruits)

# 8️⃣ count() – Count occurrences
fruits.append("apple")
print("8️⃣ Count of 'apple':", fruits.count("apple"))

# 9️⃣ index() – Get index of first occurrence
print("9️⃣ Index of 'mango':", fruits.index("mango"))

# 🔟 clear() – Remove all elements
fruits.clear()
print("🔟 After clear:", fruits)

""")
def dictionary():
    show_section("DICTIONARY", """
A Dictionary in Python is an unordered, mutable collection of key-value pairs, 
where each key is unique and maps to a specific value.
                 
It is defined using curly braces {} and allows fast data retrieval using keys
instead of indexes (like lists).
                 
                 ⚙️ 🔹 Key Features of Dictionary
    | 🧠 **Feature**        | 💬 **Explanation**                            | 💡 **Example**                             |
| --------------------- | --------------------------------------------- | ------------------------------------------ |
| 🔑 **Key-Value Pair** | Each entry has a key and its associated value | `{"name": "Akash", "age": 21}`             |
| 🚀 **Mutable**        | You can add, update, or remove items          | `student["age"] = 22`                      |
| 🧩 **Unique Keys**    | Keys must be unique, values can repeat        | `{"a": 1, "b": 1}` ✅                       |
| 🔍 **Fast Lookup**    | Accessing values by key is very efficient     | `student["name"]`                          |
| 📦 **Dynamic**        | Can hold different data types                 | `{"name": "Akash", "marks": [90, 85, 88]}` |

                 💡 Interview Highlights

✅ A dictionary is implemented using hash tables in Python.
✅ Keys must be immutable (like strings, numbers, or tuples).
✅ Supports powerful methods like .get(), .items(), .keys(), and .values().
✅ Useful for real-world data mapping (e.g., student records, database objects).
                 
                 Examples using Code

    # Creating a dictionary
student = {"name": "Akash", "age": 21, "course": "Python"}

# Accessing values
print("🎓 Name:", student["name"])
print("📅 Age:", student["age"])
print("💻 Course:", student.get("course"))

# Adding new key-value
student["city"] = "Lucknow"
print("🏙️ After adding city:", student)

""")

def dict_methods():
    show_section("DICTIONARY METHODS", """
⚙️ 🔹 Top 10 Most Useful Dictionary Methods
                 
                 | 🔢  | **Method**                   | **Description**                                                       | **Example**                       |
| --- | ---------------------------- | --------------------------------------------------------------------- | --------------------------------- |
| 1️⃣ | `get(key[, default])`        | Returns value for key; returns `default` if not found                 | `d.get("name")`                   |
| 2️⃣ | `keys()`                     | Returns a view of all keys                                            | `d.keys()`                        |
| 3️⃣ | `values()`                   | Returns a view of all values                                          | `d.values()`                      |
| 4️⃣ | `items()`                    | Returns key-value pairs as tuples                                     | `d.items()`                       |
| 5️⃣ | `update(other_dict)`         | Updates dictionary with another dictionary                            | `d.update({"age": 22})`           |
| 6️⃣ | `pop(key[, default])`        | Removes and returns value of given key                                | `d.pop("name")`                   |
| 7️⃣ | `popitem()`                  | Removes and returns last inserted key-value pair                      | `d.popitem()`                     |
| 8️⃣ | `clear()`                    | Removes all items from dictionary                                     | `d.clear()`                       |
| 9️⃣ | `copy()`                     | Returns a shallow copy of dictionary                                  | `d2 = d.copy()`                   |
| 🔟  | `setdefault(key[, default])` | Returns value if key exists; otherwise inserts key with default value | `d.setdefault("city", "Lucknow")` |

                        Examples Using Codes
            
    # 🎯 Creating a dictionary
student = {"name": "Akash", "course": "Python", "age": 21}
print("📘 Original Dictionary:", student)

# 1️⃣ get()
print("1️⃣ Name:", student.get("name"))

# 2️⃣ keys()
print("2️⃣ Keys:", list(student.keys()))

# 3️⃣ values()
print("3️⃣ Values:", list(student.values()))

# 4️⃣ items()
print("4️⃣ Items:", list(student.items()))

# 5️⃣ update()
student.update({"age": 22, "city": "Lucknow"})
print("5️⃣ After update:", student)

# 6️⃣ pop()
student.pop("course")
print("6️⃣ After pop (course removed):", student)

# 7️⃣ popitem()
student.popitem()
print("7️⃣ After popitem (last removed):", student)

# 8️⃣ copy()
copy_dict = student.copy()
print("8️⃣ Copy of dict:", copy_dict)

# 9️⃣ setdefault()
student.setdefault("course", "Python Programming")
print("9️⃣ After setdefault:", student)

# 🔟 clear()
student.clear()
print("🔟 After clear:", student)


""")

def set_concept():
    show_section("SETS", """
A Set in Python is an unordered, mutable, and unindexed collection of unique elements.
It is mainly used when you want to store multiple items without duplicates and perform fast mathematical operations like union, intersection, and difference.

Sets are defined using curly braces {} or the set() constructor.

📘 Key Points (For Interviews):
✅ No duplicate values allowed.
⚡ Fast membership testing (in keyword).
🔄 Mutable — can add or remove items.
🚫 Unordered — items have no fixed position or index.

🧠 Syntax:
                 set_name = {element1, element2, element3}
                               # or
                 set_name = set([element1, element2, element3])
Using Codes
                 
fruits = {"apple", "banana", "cherry", "apple"}  # duplicate 'apple' ignored
print(fruits)

Using set() Constructor
                 
numbers = set([1, 2, 3, 4, 2, 3])
print(numbers)



""")

def set_methods():
    show_section("SET METHODS", """
Common Set Methods:
| 🔢 No. | 🧩 Method                       | 📝 Description                                               |
| :----: | :-------------------------------| :----------------------------------------------------------- |
|   1️⃣  | `add()`                         | Adds a single element to the set.                            |
|   2️⃣  | `update()`                      | Adds multiple elements (from list, tuple, or another set).   |
|   3️⃣  | `remove()`                      | Removes a specified element; throws an error if not found.   |
|   4️⃣  | `discard()`                     | Removes a specified element safely (no error if not found).  |
|   5️⃣  | `pop()`                         | Removes and returns a random element.                        |
|   6️⃣  | `clear()`                       | Removes all elements from the set.                           |
|   7️⃣  | `union()`                       | Returns a set containing all unique elements from both sets. |
|   8️⃣  | `intersection()`                | Returns common elements from both sets.                      |
|   9️⃣  | `difference()`                  | Returns elements present in one set but not the other.       |
|   🔟   | `issubset()` / `issuperset()`  | Checks whether one set is a subset or superset of another.   |

                 
                 Using codes

    # 🎯 Demonstration of Top 10 Set Methods in Python

# Creating two sets
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print("\n✨ Original Sets:")
print("A =", A)
print("B =", B)

# 1️⃣ add()
A.add(7)
print("\n1️⃣ After add(7):", A)

# 2️⃣ update()
A.update([8, 9])
print("2️⃣ After update([8, 9]):", A)

# 3️⃣ remove()
A.remove(9)
print("3️⃣ After remove(9):", A)

# 4️⃣ discard()
A.discard(10)  # safe even if 10 not found
print("4️⃣ After discard(10):", A)

# 5️⃣ pop()
removed = A.pop()
print(f"5️⃣ pop() removed: {removed}, remaining set:", A)

# 6️⃣ union()
union_set = A.union(B)
print("6️⃣ Union of A & B:", union_set)

# 7️⃣ intersection()
intersect_set = A.intersection(B)
print("7️⃣ Intersection of A & B:", intersect_set)

# 8️⃣ difference()
diff_set = A.difference(B)
print("8️⃣ Difference of A - B:", diff_set)

# 9️⃣ issubset()
subset_check = {3, 4}.issubset(B)
print("9️⃣ Is {3,4} subset of B?", subset_check)

# 🔟 issuperset()
superset_check = B.issuperset({3, 4})
print("🔟 Is B superset of {3,4}?", superset_check)

# Finally clear
A.clear()
print("\n🧹 After clear():", A)

""")

def conditional():
    show_section("CONDITIONAL STATEMENTS", """
🧠 Definition

Conditional Statements in Python are used to make decisions in a
program based on certain conditions.
                
They allow the program to execute different blocks of code depending
on whether a condition is True or False.

👉 In simple terms:

“If something is true, do this — otherwise, do something else.”

These statements are the foundation of decision-making and logic building in Python.

💡 Types of Conditional Statements:

1️⃣ if statement
2️⃣ if-else statement
3️⃣ if-elif-else ladder
                 
                 🧩 General Syntax:
if condition:
    # code executed if condition is True
elif another_condition:
    # code executed if the above condition is False but this one is True
else:
    # code executed if all conditions are False

⚡ Example 1 — Simple If
x = 10
if x > 5:
    print("✅ x is greater than 5")

                        🎯 Quick Interview Tips:

✅ Indentation is mandatory in Python; 4 spaces are standard.
✅ You can combine conditions using logical operators (and, or, not).
✅ if statements can be nested for complex conditions.

""")

def if_else():
    show_section("IF-ELSE", """
⚡ Example 1 — If Else
num = 8
if num % 2 == 0:
    print("✅ Even number")
else:
    print("❌ Odd number")

""")

def if_elif_else():
    show_section("IF-ELIF-ELSE", """
⚡ Example 1 — If Elif Else Ladder
marks = 85

if marks >= 90:
    print("🏆 Grade: A+")
elif marks >= 75:
    print("🥇 Grade: A")
elif marks >= 60:
    print("🥈 Grade: B")
else:
    print("📘 Grade: C")
""")

def while_loop():
    show_section("WHILE LOOP", """
A while loop in Python is used to execute a block of code repeatedly 
as long as a given condition remains True.
It is mostly used when the number of iterations is not known in 
advance — the loop continues until the condition becomes False.

👉 In simple words:

“Repeat this task while the condition is true.”
                 
🧩 Syntax:
                 while condition:
                 # block of code
            📌 The condition is checked before each iteration.
                If it evaluates to True, the loop runs; if False, the loop stops.

💡 Example 1 — Basic While Loop
count = 1
while count <= 5:
    print("Iteration:", count)
    count += 1

💡 Example 2 — Using While with Condition
num = 10
while num > 0:
    print(num, end=" ")
    num -= 2

                 ⚠️ Important Note (Interview Tip):

Always make sure the condition becomes False at some point.
Otherwise, your loop will become an infinite loop ♾️

💡 Example 3 — Infinite Loop (Be Careful)
while True:
print("This will run forever unless stopped manually!")
                 
🧠 Example 4 — While Loop with Else Clause
i = 1
while i <= 3:
    print("Processing:", i)
    i += 1
else:
    print("✅ All tasks completed successfully!")



""")

def for_loop():
    show_section("FOR LOOP", """
🧠 Definition (Crisp + Interview-Oriented)

A for loop in Python is used to iterate over a sequence 
(like a list, tuple, string, or range) and execute a block of
code for each element in that sequence.
                 
It is mostly used when the number of iterations is known or fixed.

👉 In simple words:

“Do this task for every item in a collection.”
                 
🧩 Syntax:
for variable in sequence:
    # block of code
📌 After each iteration, variable takes the next value from the sequence.

💡 Example 1 — Looping Through a List
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print("🍎 Fruit:", fruit)

💡 Example 2 — Using Range
for i in range(1, 6):  # 1 to 5
    print("Iteration:", i)

💡 Example 3 — Looping Through a String
word = "Python"
for letter in word:
    print("Letter:", letter)

⚡ Advanced Tip
1️⃣ You can combine for loops with else:
for i in range(3):
    print(i)
else:
    print("✅ Loop completed successfully!")

2️⃣ Use nested loops to iterate over 2D structures like lists of lists.
3️⃣ Loop control keywords:

break → exit loop immediately
continue → skip current iteration
pass → do nothing (placeholder)
""")
def Methods_for_loop():
    show_section("Methods in FOR LOOP", """ 
1. Basic For Loop

for i in range(5):
    print(i)
                   
Output: 0
        1
        2
        3
        4
_______________________________________________
                 
2. For Horizontally
                 
for i in range(5):
    print(i, end=" ")

output: 0 1 2 3 4
________________________________________________
                 
3. using | for horizontal 
                 
for i in range(5):
    print(f"{i}", end="  |  ")

Output: 0  |  1  |  2  |  3  |  4  |
__________________________________________________
                 
4. Comma-Separated Format
            
for i in range(5):
    print(i, end=", ")

Output: 0, 1, 2, 3, 4,
__________________________________________________
                 
5. Square Bracket List Style

print([i for i in range(5)])

output: [0, 1, 2, 3, 4]
___________________________________________________
                 
6. For Loop With List
                
nums = [10, 20, 30]
for n in nums:
    print(n)

Output: 10
        20
        30
___________________________________________________
                
7. For Loop With String
                 
for ch in "Python":
    print(ch)

Output: P
        y
        t
        h
        o
        n
___________________________________________________
                 
8. For Loop With Range(start, stop, step)
            
for i in range(1, 10, 2):
    print(i)

Output: 1
        3
        5
        7
        9
___________________________________________________

9. For Loop With Else Clause
                 
for i in range(3):
    print(i)
else:
    print("Loop Finished")

Output: 0
        1
        2
        Loop Finished
____________________________________________________
                 
10. Loop With Break
    
for i in range(5):
    if i == 3:
        break
    print(i)

Output: 0
        1
        2
_____________________________________________________
                 
11. Loop With Continue
                 
for i in range(5):
    if i == 2:
        continue
    print(i)

output: 0
        1
        3
        4
________________________________________________________
                 
12. Nested For Loop

for i in range(3):
    for j in range(2):
        print(i, j)

output: 0 0
        0 1
        1 0
        1 1
        2 0
        2 1
________________________________________________________
                 
13. For Loop Over Dictionary (Keys)
            
data = {"a": 10, "b": 20}

for key in data:
    print(key)

output: a
        b
________________________________________________________
            
14. For Loop Over Dictionary (Values)
                 
for value in data.values():
    print(value)

output: 10
        20
__________________________________________________________
                   
15. For Loop Over Dictionary (Items)

for k, v in data.items():
    print(k, v)

output: a 10
        b 20
__________________________________________________________
                 
16. Loop With enumerate()
(Used when you want index + value)
                 
fruits = ["apple", "banana", "mango"]

for index, name in enumerate(fruits):
    print(index, name)

Output: 0 apple
        1 banana
        2 mango
__________________________________________________________
                 
17. Loop With zip()
(Used when looping over 2 lists together)

names = ["A", "B", "C"]
scores = [90, 80, 85]

for n, s in zip(names, scores):
    print(n, s)

Output: A 90
B 80
C 85
______________________________________________________________
                 
18. List Comprehension (Short For Loop)

squares = [x*x for x in range(5)]
print(squares)
                          
output: [0, 1, 4, 9, 16]
    
19. For Loop With Pass

for i in range(3):
    pass
print("Done")

Output: Done
_________________________________________________________________
                 
20. For Loop With Tuple
            
for item in (1, 2, 3):
    print(item)

output: 1
        2
        3
_________________________________________________________________
                 
21. For Loop With Set
        
for n in {10, 20, 30}:
    print(n)

Output: (order may change)
___________________________________________________________________
                             
22. Reverse Loop

for i in reversed(range(5)):
    print(i)

output: 4
        3
        2
        1
        0
______________________________________________________________________
 """)


def file_handling():
    show_section("FILE HANDLING", """
File Handling in Python is the process of creating, reading, writing, 
and managing files stored on a computer’s disk. It allows a Python program 
to store data permanently, retrieve it later, and modify it when needed —
 unlike variables, whose data is lost when the program ends.

Python provides a built-in function called open() to access files in 
different modes ('r', 'w', 'a', 'x', etc.) and a set of powerful file
object methods (like read(), write(), readline(), seek(), etc.) to handle
 file operations efficiently.

It’s one of the most important topics in real-world programming because 
almost every application — whether it’s a web app, data analysis script,
 or automation tool — needs to store or read data from files.

💡 In Simple Words:

File handling in Python helps us to save information permanently
in text or binary form, read it back when needed, and update or
delete it efficiently — just like how humans use notebooks to store
and retrieve data later. 🗂️

📘 Key Features:

✅ Allows both text and binary file operations.
✅ Prevents data loss by saving results permanently.
✅ Supports automatic file closing using the with statement.
✅ Essential for data persistence, logging, and configuration management.
""")

def Methods_File_Handling():
    show_section("Methods of File Handling", """
# 📂 FILE HANDLING IN PYTHON - COMPLETE DEMO

# Step 1️⃣: Writing data to a file
print("📝 Step 1: Writing data to file...")
with open("example.txt", "w") as file:
    file.write("Hello, Python Learner!\n")
    file.write("Welcome to File Handling Tutorial.\n")
    file.write("Let's explore important file methods.\n")
print("✅ Data written successfully!\n")

# Step 2️⃣: Reading full content using read()
print("📖 Step 2: Reading full content using read()")
with open("example.txt", "r") as file:
    content = file.read()
    print("🔹 File Content:\n", content)

# Step 3️⃣: Reading line by line using readline()
print("📜 Step 3: Reading line by line using readline()")
with open("example.txt", "r") as file:
    line1 = file.readline()
    line2 = file.readline()
    print("🔹 Line 1:", line1.strip())
    print("🔹 Line 2:", line2.strip())

# Step 4️⃣: Reading all lines as a list using readlines()
print("\n📋 Step 4: Using readlines() to get list of lines")
with open("example.txt", "r") as file:
    lines = file.readlines()
    print("🔹 Lines as list:", lines)

# Step 5️⃣: Appending new content using 'a' mode
print("\n➕ Step 5: Appending new text using 'a' mode")
with open("example.txt", "a") as file:
    file.write("Now we are appending new data!\n")
    file.write("File handling is fun! 😄\n")
print("✅ Data appended successfully!\n")

# Step 6️⃣: Using tell() and seek() methods
print("🧭 Step 6: Using tell() and seek()")
with open("example.txt", "r") as file:
    print("🔹 Current position (using tell()):", file.tell())
    file.seek(6)  # Move to position 6
    print("🔹 After seek(6), new position:", file.tell())
    print("🔹 Reading from new position:", file.read(10))

# Step 7️⃣: Using truncate() to shorten file content
print("\n✂️ Step 7: Using truncate() to shorten file")
with open("example.txt", "r+") as file:
    file.truncate(40)  # Keep only first 40 characters
print("✅ File truncated to 40 characters!\n")

# Step 8️⃣: Final Reading after truncation
print("📚 Step 8: Final reading after truncate()")
with open("example.txt", "r") as file:
    print("🔹 Final Content:\n", file.read())

# Step 9️⃣: Checking file closed status
file = open("example.txt", "r")
print("\n📁 Step 9: Checking file status")
print("🔹 Is file closed?", file.closed)
file.close()
print("🔹 After closing, is file closed?", file.closed)

""")

def exception_handling():
    show_section("EXCEPTION HANDLING", """
⚠️ Exception Handling in Python
🧠 Definition:

Exception Handling in Python is a mechanism that allows a program to detect 
and handle runtime errors without stopping the entire program’s execution.
                 
It ensures the program runs smoothly, even when unexpected situations
(like division by zero, file not found, or wrong input) occur.

Python uses try, except, else, and finally blocks to 
handle exceptions in a structured way.

🧩 Key Keywords in Exception Handling
                 
| Keyword   |            Description                      |
| --------- | ------------------------------------------- |
| `try`     | Code block that may cause an error          |
| `except`  | Handles the error if it occurs              |
| `else`    | Executes if no exception occurs             |
| `finally` | Always executes (cleanup actions)           |
| `raise`   | Manually raises a custom error              |
| `assert`  | Tests a condition; raises an error if False |
                
for Examples via code

print("⚙️ EXCEPTION HANDLING IN PYTHON\n")

try:
    # Step 1️⃣: Risky operations
    print("🧮 Performing division...")
    num1 = int(input("Enter numerator: "))
    num2 = int(input("Enter denominator: "))
    result = num1 / num2

except ZeroDivisionError:
    print("❌ Error: Division by zero is not allowed!")

except ValueError:
    print("⚠️ Error: Please enter only numbers!")

else:
    # Executed only if no exception occurs
    print("✅ Division successful!")
    print(f"Result = {result}")

finally:
    # Always executes (cleanup work)
    print("🧹 This block always runs (Even if error occurs)\n")

# Step 2️⃣: Using raise to generate custom exception
try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise ValueError("🚫 You must be at least 18 years old!")
    print("🎉 You are eligible!")

except ValueError as e:
    print("⚠️ Exception caught:", e)

# Step 3️⃣: Using assert
print("\n🔍 Using assert statement:")
x = int(input("Enter a positive number: "))
assert x > 0, "❌ Number must be positive!"
print("✅ You entered a valid number.")

# Step 4️⃣: Custom Exception Example
class NegativeNumberError(Exception):
    ""Custom exception for negative numbers""
            pass

try:
    num = int(input("\nEnter a number: "))
    if num < 0:
        raise NegativeNumberError("🚫 Negative numbers are not allowed!")
    print("✅ You entered:", num)

except NegativeNumberError as ne:
    print("⚠️ Custom Exception:", ne)


""")

def oops_concept():
    show_section("OOPs CONCEPT", """
💡 Definition

Object-Oriented Programming (OOP) is a programming paradigm that organizes a
program into objects, where each object represents a real-world entity with 
data (attributes) and behavior (methods).

🗝️ Key Idea: Instead of writing scattered code, OOP allows you to model
real-world problems and design reusable, maintainable programs.
                 
🌟 Importance & Why We Use OOP
                 
| 🔢  | Feature                 | Importance / Use                                      |
| --- | ----------------------- | ----------------------------------------------------- |
| 1️⃣ | **Real-World Modeling** | Easier to think and code like humans think.           |
| 2️⃣ | **Reusability**         | Classes and objects can be reused across projects.    |
| 3️⃣ | **Modularity**          | Break large programs into smaller, manageable pieces. |
| 4️⃣ | **Encapsulation**       | Protect data from unauthorized access.                |
| 5️⃣ | **Abstraction**         | Hide complex logic, expose only essentials.           |
| 6️⃣ | **Polymorphism**        | Same action behaves differently based on context.     |
| 7️⃣ | **Maintainability**     | Changes in one part don’t affect the whole program.   |
| 8️⃣ | **Scalability**         | Easy to extend programs without rewriting code.       |

🧠 Important Keywords in OOP (Focus Points)

| Keyword                      | Meaning / Use                                                             |
| ---------------------------- | ------------------------------------------------------------------------- |
| **Object**                   | Real-world entity created from a class (later section).                   |
| **Class**                    | Blueprint or template for creating objects (later section).               |
| **Attributes**               | Data/properties of an object (e.g., `name`, `marks`).                     |
| **Methods**                  | Actions/behaviors that an object can perform (e.g., `calculate_grade()`). |
| **Constructor** (`__init__`) | Special method to initialize object data (covered in Class section).      |
| **Encapsulation**            | Bundling data and methods, controlling access using public/private.       |
| **Abstraction**              | Hiding complexity, exposing only what’s necessary.                        |
| **Inheritance**              | Allows one class to inherit properties & methods of another.              |
| **Polymorphism**             | Same method works differently for different objects.                      |

Example using code

                 # 🌟 OOP Conceptual Example

class BankAccount:  # Blueprint (class) concept
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"💰 {amount} deposited. New balance: {self.balance}")
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"🏧 {amount} withdrawn. Remaining balance: {self.balance}")
        else:
            print("❌ Insufficient balance!")

# Objects represent real accounts
account1 = BankAccount("Ravi", 5000)
account2 = BankAccount("Anita", 8000)

# Using methods (behavior)
account1.deposit(1500)
account2.withdraw(2000)

🧩 Key Takeaways (OOP Focus)

OOP helps think like a designer, not just a coder.
Use Cases: Game development, GUI apps, simulations, banking software, etc.
Always focus on these keywords: Object, Class, Attributes, Methods, Constructor,
Encapsulation, Abstraction, Inheritance, Polymorphism.

Importance: Makes programs reusable, modular, secure, and scalable.                

""")

def class_object():
    show_section("CLASS AND OBJECT", """
A Class in Python is a blueprint or template for creating objects.
It defines what data (attributes) and what actions (methods) the objects will have.

🗝️ Key Idea:
Think of a class as a design or mold — it itself does nothing,
but you can create objects (real instances) from it.

🌟 Importance of Classes

✅ Reusability: One class can be used to create multiple objects.
✅ Organization: Encapsulates data and behavior in one place.
✅ Maintainability: Makes large programs modular and easy to update.
✅ Real-World Modeling: Helps represent entities like students, cars, bank accounts.
✅ Foundation of OOP: Classes are the building blocks for objects, inheritance,
    polymorphism, and encapsulation.
                 
🧠 Important Keywords Related to Class
                 
| Keyword                      | Meaning / Use                                       |
| ---------------------------- | --------------------------------------------------- |
| **Class**                    | Blueprint for objects                               |
| **Object**                   | Instance of a class                                 |
| **Attributes**               | Variables storing object data                       |
| **Methods**                  | Functions defining object behavior                  |
| **Constructor (`__init__`)** | Special method to initialize objects                |
| **Self**                     | Represents the instance of the class                |
| **Encapsulation**            | Keeping data & methods together, controlling access |

💻 Example – Class and Objects
                 
print("✨ Python Class Example ✨\n")

# Step 1️⃣: Define a class
class Student:
    def __init__(self, name, roll, marks):
        self.name = name      # Attribute
        self.roll = roll      # Attribute
        self.marks = marks    # Attribute
    
    def show_details(self):   # Method
        print(f"👩‍🎓 Name: {self.name}")
        print(f"🧾 Roll No: {self.roll}")
        print(f"📊 Marks: {self.marks}")
    
    def grade(self):          # Method
        if self.marks >= 90:
            print("🏅 Grade: A+")
        elif self.marks >= 75:
            print("🥈 Grade: A")
        elif self.marks >= 60:
            print("🥉 Grade: B")
        else:
            print("⚠️ Grade: C or Below")

# Step 2️⃣: Create objects
student1 = Student("Riya", 101, 92)
student2 = Student("Amit", 102, 78)

# Step 3️⃣: Use methods
print("🎓 Student Details:\n")
student1.show_details()
student1.grade()
print()
student2.show_details()
student2.grade()

🧩 Key Points to Remember

1. Class = Blueprint, Object = Instance of that blueprint.
2. Use __init__ to initialize attributes automatically when creating objects.
3. Self refers to the current object instance.
4. Methods define behavior, attributes store data.
5. Classes allow reusability, modularity, and real-world modeling.
""")

def Concept_of_Object():
    show_section("Concept of Object", """ 

💡 Definition

An Object is a real instance of a class.
It represents a concrete entity in your program, created using a class blueprint.

🗝️ Key Idea:
While a class is the “design” or blueprint, an object is the actual thing you can use
in your program.

🌟 Importance of Objects

✅ Represents Real-World Entities – Like students, cars, bank accounts.
✅ Enables Reusability – One class can create multiple objects with different values.
✅ Encapsulates Data & Behavior – Each object stores its own attributes and can perform its own methods.
✅ Foundation of OOP – Objects make OOP concepts like inheritance and polymorphism practical.
✅ Dynamic Interaction – Objects can interact with each other through methods.

🧠 Important Keywords

| Keyword        | Meaning / Use                             |
| -------------- | ----------------------------------------- |
| **Object**     | Instance of a class                       |
| **Instance**   | Another word for object                   |
| **Attributes** | Data specific to an object                |
| **Methods**    | Functions that operate on the object      |
| **Identity**   | Unique address of the object in memory    |
| **State**      | Current values of the object’s attributes |
| **Behavior**   | Methods define how object acts            |

💻 Example – Objects in Python
                 
print("✨ Python Object Example ✨\n")

# Step 1: Define a Class
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def start(self):
        print(f"🚗 {self.color} {self.brand} is starting...")

    def stop(self):
        print(f"🛑 {self.color} {self.brand} has stopped.")

# Step 2: Create Objects (instances of Car)
car1 = Car("BMW", "Blue")
car2 = Car("Tesla", "Red")

# Step 3: Use object methods
car1.start()
car2.start()
car1.stop()
car2.stop()

🧩 Key Points to Remember

1. Object = Instance of Class.
2 Each object has its own copy of attributes (state). 
3. Objects use methods to perform actions (behavior).
4. Multiple objects can be created from a single class.
5. Objects are the core of real-world programming in Python.
""") 

def Attribute_of_object():
    show_section("🧩 Attributes & Methods in Python Objects", """ 

💡 Definition

Attributes:

Attributes are variables that belong to an object (instance) or class.
They represent the state or data of an object.

Methods:
        Methods are functions that belong to a class/object.

They define the behavior or actions of an object.

🗝️ Key Idea:

1. Attributes = Data
2. Methods = Behavior
Together, they define what the object “has” and what it “does.”

🌟 Types of Attributes
                 
| Type                   | Description               | Example       |
| ---------------------- | ------------------------- | ------------- |
| **Instance Attribute** | Unique to each object     | `self.name`   |
| **Class Attribute**    | Shared across all objects | `school_name` |

🌟 Types of Methods
                 
| Type                | Description                                                     | Example                                   |
| ------------------- | --------------------------------------------------------------- | ----------------------------------------- |
| **Instance Method** | Uses instance data                                              | `def show_details(self):`                 |
| **Class Method**    | Uses class data, decorated with `@classmethod`                  | `@classmethod def set_school(cls, name):` |
| **Static Method**   | Independent method inside class, decorated with `@staticmethod` | `@staticmethod def greet():`              |
| **Dunder Methods**  | Special methods like `__init__`, `__str__`                      | `def __str__(self):`                      |

💻 Example – Attributes & Methods
                 
print("✨ Python Attributes & Methods Example ✨\n")

class Student:                                                        ||      OutPut:
    # Class attribute (shared)                                        ||      ✨ Python Attributes & Methods Example ✨
    school_name = "Bright Future School"                              ||         👩‍🎓 Name: Riya    
    def __init__(self, name, marks):  # Constructor                   ||         📊 Marks: 92
        self.name = name            # Instance attribute              ||         🏫 School: Bright Future School       
        self.marks = marks          # Instance attribut               ||
                                                                      ||         👩‍🎓 Name: Amit
    # Instance method                                                 ||         📊 Marks: 78
    def show_details(self):                                           ||         🏫 School: Bright Future School      
        print(f"👩‍🎓 Name: {self.name}")                                ||
        print(f"📊 Marks: {self.marks}")
        print(f"🏫 School: {Student.school_name}")
    
    # Class method
    @classmethod
    def set_school(cls, name):
        cls.school_name = name
    
    # Static method
    @staticmethod
    def greet():
        print("🌟 Welcome to Python OOP Learning! 🌟")
    
    # Dunder method
    def __str__(self):
        return f"{self.name} scored {self.marks} marks"

# Objects
student1 = Student("Riya", 92)                                 | 
student2 = Student("Amit", 78)

# Using instance method
student1.show_details()
print()
student2.show_details()

# Using class method
Student.set_school("Future Leaders Academy")
print("\n📌 After changing school name:")
student1.show_details()
student2.show_details()

# Using static method
print()
Student.greet()

# Using dunder method
print("\n📝 Using __str__ method:")
print(student1)
print(student2)
                 
🧩 Key Points to Remember

1. Instance attributes are unique for each object; class attributes are shared.
2. Instance methods use instance data; class methods use class data; static methods don’t use either.
3. Dunder methods are special built-in methods that define object behavior (__init__, __str__, etc.).
4. Attributes and methods together define the state and behavior of objects.
5. Always use self to refer to instance attributes in methods.
                 
💡 Pro Tip for Students:

Think of it like this:

1. Attributes = What the object has
2. Methods = What the object can do
3. Dunder = Secret powers built into the object ⚡

""")

def Concept_of_Encapsulation():
    show_section("🧩 Concept of Encapsulation", """ 

🔒 Encapsulation in Python
💡 Definition

Encapsulation is an OOP concept that bundles data (attributes) and methods (functions) together 
inside a class and restricts direct access to some of the object's components.

🗝️ Key Idea:
Protect your data and allow controlled access through methods.
“Keep data safe, control how it is used.”

🌟 Importance of Encapsulation

✅ Data Protection: Prevents unwanted modifications.
✅ Controlled Access: Only authorized methods can access or modify private data.
✅ Flexibility: You can change the internal implementation without affecting external code.
✅ Foundation for Security in OOP: Essential for professional-grade software.
                
🧠 Types of Attributes in Encapsulation

| Type          | Access                             | Syntax Example   | Notes                            |
| ------------- | ---------------------------------- | ---------------- | -------------------------------- |
| **Public**    | Accessible anywhere                | `self.name`      | Default, no underscore           |
| **Protected** | Accessible within class & subclass | `self._marks`    | Single underscore                |
| **Private**   | Accessible only inside the class   | `self.__balance` | Double underscore, name mangling |

💻 Example – Encapsulation
                 
print("🔒 Python Encapsulation Example 🔒\n")

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner        # Public attribute
        self._balance = balance   # Protected attribute
        self.__pin = 1234         # Private attribute

    # Public method to access private data safely
    def show_balance(self):
        print(f"🏦 {self.owner}, your balance is: {self._balance}")

    # Method to safely change private attribute
    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin:
            self.__pin = new_pin
            print("✅ PIN changed successfully!")
        else:
            print("❌ Wrong PIN! Access denied.")

# Objects
account = BankAccount("Ravi", 5000)

# Accessing public attribute
print(account.owner)

# Accessing protected attribute (possible but not recommended)
print(account._balance)

# Accessing private attribute (will cause error if uncommented)
# print(account.__pin)

# Using methods to access/change private attribute
account.show_balance()
account.change_pin(1234, 5678)

🧾 Expected Output
                 
                 🔒 Python Encapsulation Example 🔒

Ravi
5000
🏦 Ravi, your balance is: 5000
✅ PIN changed successfully!

🧩 Key Points to Remember

1. Public attributes → Accessible from anywhere.
2. Protected attributes → Accessible within class & subclasses (convention).
3. Private attributes → Only accessible inside the class; use methods to interact.
4. Encapsulation = Data Security + Controlled Access.
5. Helps maintain and scale programs safely.
                 
💡 Pro Tip for Students:

Think of encapsulation like a real bank account:

1. You can see your account holder name (public)
2. Your balance is semi-private (protected)
3. Your PIN is secret (private) — only your methods can change it! 🏦🔐
""")

def Concept_of_Inheritance():
    show_section("🧩 Concept of Inheritance", """ 

🌳 Inheritance in Python
💡 Definition

Inheritance is an OOP concept that allows a class (called child/subclass) to acquire attributes
and methods from another class (called parent/superclass).

🗝️ Key Idea:
Reuse code efficiently and establish a “is-a” relationship between classes.

🌟 Importance of Inheritance

✅ Code Reusability: Avoids rewriting code.
✅ Extensibility: Add or override features without changing the parent class.
✅ Organization: Creates a hierarchical structure for related classes.
✅ Foundation for Polymorphism: Makes method overriding possible.
                 
🧠 Types of Inheritance
            
| Type                         | Description                                           | Example                          |
| ---------------------------- | ----------------------------------------------------- | -------------------------------- |
| **Single Inheritance**       | One child class inherits from one parent class        | `class Student(Person):`         |
| **Multiple Inheritance**     | One child class inherits from multiple parent classes | `class Child(Parent1, Parent2):` |
| **Multilevel Inheritance**   | Chain of inheritance                                  | `Grandparent -> Parent -> Child` |
| **Hierarchical Inheritance** | Multiple child classes inherit from one parent        | `Child1(Parent), Child2(Parent)` |

💻 Example – Single & Multiple Inheritance
    
print("🌳 Python Inheritance Example 🌳\n")

# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def show_person(self):
        print(f"👤 Name: {self.name}, Age: {self.age}")

# Single Inheritance: Student inherits from Person
class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)  # Using super() to call parent constructor
        self.grade = grade
    
    def show_student(self):
        print(f"📊 Grade: {self.grade}")

# Multiple Inheritance Example
class Athlete:
    def sport(self):
        print("🏅 Plays Football")

class SportsStudent(Student, Athlete):
    pass

# Creating objects
student1 = Student("Riya", 16, "A+")
sports_student = SportsStudent("Amit", 17, "A")

# Using methods
student1.show_person()
student1.show_student()
print()
sports_student.show_person()
sports_student.show_student()
sports_student.sport()

🧩 Key Points to Remember

1. Child class inherits attributes and methods of parent class.
2. super() allows calling parent class methods or constructor.
3. Single inheritance: One parent → one child.
4. Multiple inheritance: One child → multiple parents.
5. Inheritance promotes code reuse and logical hierarchy.

💡 Pro Tip for Students:

Think of inheritance like a family tree:

1. Children inherit traits from parents,
2. Can add new features,
3. Can override certain behaviors. 🌳✨
""") 
def Concept_of_Polymorphism():
    show_section("🧩 Concept of Polymorphism", """ 
🎭 Polymorphism in Python
💡 Definition

Polymorphism is an OOP concept that allows objects of different classes to be treated in the same way,
 or methods with the same name to behave differently depending on the object.

🗝️ Key Idea:
“One name, many forms.”
The same method name can have different implementations in different classes or contexts.

🌟 Importance of Polymorphism

✅ Flexibility: Same interface works for different objects.
✅ Code Reusability: Avoids writing multiple method names for similar actions.
✅ Simplifies Programming: Lets you focus on what to do, not how to do it.
✅ Foundation for Advanced OOP: Essential for method overriding, operator overloading, and duck typing.

🧠 Types of Polymorphism in Python

| Type                  | Description                                                                                | Example                      |
| --------------------- | ------------------------------------------------------------------------------------------ | ---------------------------- |
| **Method Overriding** | Child class redefines a parent class method                                                | `def speak(self):`           |
| **Duck Typing**       | Objects of different classes can be used interchangeably if they implement the same method | `bird.fly(), airplane.fly()` |

                 
💻 Example – Polymorphism

print("🎭 Python Polymorphism Example 🎭\n")

# Method Overriding
class Animal:
    def speak(self):
        print("Some generic animal sound")

class Dog(Animal):
    def speak(self):
        print("🐶 Woof! Woof!")

class Cat(Animal):
    def speak(self):
        print("🐱 Meow! Meow!")

# Using objects
animals = [Dog(), Cat(), Animal()]

for a in animals:
    a.speak()  # Same method name, different behavior

print("\n--- Duck Typing Example ---")

class Bird:
    def fly(self):
        print("🕊️ Bird is flying")

class Airplane:
    def fly(self):
        print("✈️ Airplane is flying")

def lets_fly(entity):
    entity.fly()  # Works for any object with fly() method

lets_fly(Bird())
lets_fly(Airplane())

🧩 Key Points to Remember

1. Polymorphism = One name, many forms.
2. Method overriding: Child class changes parent method behavior.
3. Duck typing: Python is dynamic; if it behaves like a duck (has method), it’s used.
4. Simplifies code readability and reusability.
5. Works perfectly with inheritance, objects, and OOP design.

💡 Pro Tip for Students:

1. Think of polymorphism like this:
2. “Speak” method for Dog → Woof!
3. “Speak” method for Cat → Meow!
4. Same action, different outcome depending on the object. 🎭✨
""") 

def Concept_of_Abstraction():
    show_section("🧩 Concept of Polymorphism", """
🕵️‍♂️ Abstraction in Python
💡 Definition

Abstraction is an OOP concept that hides the internal implementation details of a class and shows
 only the necessary functionality to the user.

🗝️ Key Idea:
“Show what is needed, hide the rest.”
Users interact with what an object does, not how it does it.

🌟 Importance of Abstraction

✅ Simplifies Complexity: Users don’t need to understand internal workings.
✅ Data Hiding: Protects internal logic from misuse.
✅ Modular Code: Changes in implementation don’t affect user interface.
✅ Foundation for Large Programs: Makes complex systems manageable.
                 
🧠 Key Concepts
                 
| Concept             | Description                                                  |
| ------------------- | ------------------------------------------------------------ |
| **Abstract Class**  | Class that cannot be instantiated, contains abstract methods |
| **Abstract Method** | Method declared in abstract class without implementation     |
| **@abstractmethod** | Decorator from `abc` module to define abstract methods       |

💻 Example – Abstraction in Python

from abc import ABC, abstractmethod

print("🕵️‍♂️ Python Abstraction Example 🕵️‍♂️\n")

# Abstract class
class Vehicle(ABC):
    
    @abstractmethod
    def start_engine(self):
        pass  # Abstract method, no implementation
    
    @abstractmethod
    def stop_engine(self):
        pass

# Subclass providing concrete implementation
class Car(Vehicle):
    def start_engine(self):
        print("🚗 Car engine started!")
    
    def stop_engine(self):
        print("🛑 Car engine stopped!")

class Bike(Vehicle):
    def start_engine(self):
        print("🏍️ Bike engine started!")
    
    def stop_engine(self):
        print("🛑 Bike engine stopped!")

# Using objects
car = Car()
bike = Bike()

car.start_engine()
car.stop_engine()
print()
bike.start_engine()
bike.stop_engine()

🧩 Key Points to Remember

1. Abstract classes cannot be instantiated directly.
2. Abstract methods must be implemented in child classes.
3. Abstraction hides complexity and shows only essential details.
4. Makes large programs modular, secure, and maintainable.
5. Works perfectly with OOP concepts like inheritance and polymorphism.
                 
💡 Pro Tip for Students:

1. Think of abstraction like using a TV remote:
2. You press buttons (start/stop)
3. You don’t see the internal electronics
4. You only care about the action, not the inner workings. 📺✨
 """)

def Additional_OOP_Utilities():
    show_section("🧩 Additional OOP Utilities in Python", """ 
💡 Definition

Python provides built-in functions and attributes to inspect, verify, and interact with objects and classes. 
These utilities help debug, understand, and control OOP behavior.

🗝️ Key Idea:
“Tools to peek inside objects and classes safely.”

🌟 Importance of OOP Utilities

✅ Check object type: Ensure correct usage (isinstance()).
✅ Check class relationships: Verify inheritance (issubclass()).
✅ Inspect attributes/methods: Know what an object has (dir()).
✅ View object state: See instance variables and their values (__dict__).
✅ Debug & Maintain Programs: Very useful for professional coding.

🧠 Key Utilities
                 
| Utility                           | Description                                                        |
| --------------------------------- | ------------------------------------------------------------------ |
| **isinstance(object, classinfo)** | Checks if object is an instance of a class or tuple of classes     |
| **issubclass(class, classinfo)**  | Checks if class is a subclass of another class or tuple of classes |
| **dir(object)**                   | Returns a list of attributes and methods of object                 |
| **`__dict__`**                    | Returns dictionary of an object’s writable attributes              |

💻 Example – OOP Utilities
                 
print("🛠️ Python OOP Utilities Example 🛠️\n")

# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Child class
class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

# Objects
person1 = Person("Riya", 30)
student1 = Student("Amit", 16, "A+")

# Using isinstance()
print(f"👤 Is person1 an instance of Person? {isinstance(person1, Person)}")
print(f"👨‍🎓 Is student1 an instance of Person? {isinstance(student1, Person)}")
print(f"👨‍🎓 Is student1 an instance of Student? {isinstance(student1, Student)}\n")

# Using issubclass()
print(f"📌 Is Student a subclass of Person? {issubclass(Student, Person)}")
print(f"📌 Is Person a subclass of Student? {issubclass(Person, Student)}\n")

# Using dir()
print("🔍 Attributes and methods of student1 object:")
print(dir(student1), "\n")

# Using __dict__
print("🗂️ Instance attributes of student1:")
print(student1.__dict__)

🧩 Key Points to Remember

1. isinstance() → Checks if an object belongs to a class.
2. issubclass() → Checks if a class inherits from another class.

3. dir() → Lists all attributes and methods (helpful for debugging).

4. __dict__ → Shows instance variables and their values.

5. These utilities help inspect objects, debug, and write professional code.

💡 Pro Tip for Students:

Think of it like checking your backpack:

1. isinstance() → Is this thing a notebook?
2. issubclass() → Is this type of notebook derived from a science notebook?
3. dir() → What’s inside the backpack?
4. __dict__ → Exact contents with quantity and names 🎒✨
""")

def Modules_and_Pip():
    show_section("🧩 Modules_and_Pip", """ 
🧠 Definition

In Python, a module is a file that contains Python code — such as functions, variables,
 or classes — that can be imported and reused in other programs.
                 
It helps in organizing code and reducing repetition.

📘 Example:
                 import math
                 print(math.sqrt(16))         # Output: 4.0
        
📚 Types of Modules

| Type                    | Description                      | Examples                           | How to Use          |
| ----------------------- | -------------------------------- | ---------------------------------- | ------------------- |
| **Built-in Module**     | Already included with Python     | `math`, `os`, `random`, `datetime` | `import math`       |
| **User-defined Module** | Created by the programmer        | Custom files like `mymodule.py`    | `import mymodule`   |
| **External Module**     | Installed separately using `pip` | `numpy`, `pandas`, `requests`      | `pip install numpy` |

Representation:-
                 
                                        ┌─────────────────────────────┐
                                        │         MODULES             │
                                        └────────────┬────────────────┘
                                                     │
                                    ┌────────────────┼──────────────────┐
                                    │                │                  │ 
                                 Built-in        User-defined         External
                                    Modules          Modules          Modules
                                    (math, os)    (own file code)     (numpy, pandas)

⚙️ pip (Python Installer Package)

pip is a tool used to install and manage external Python libraries.  
                 
Full form of Pip: PIP INSTALL PACKAGE

Helpful Table
                 
| Command                     | Function                    | Example               |
| --------------------------- | --------------------------- | --------------------- |
| `pip install module_name`   | Installs a module           | `pip install numpy`   |
| `pip uninstall module_name` | Removes a module            | `pip uninstall numpy` |
| `pip list`                  | Shows all installed modules | `pip list`            |

🪜 Process to Download a Module Using pip

| Step | Action                         | Example              |
| ---- | ------------------------------ | -------------------- |
| 1.   | Open Command Prompt / Terminal | —                    |
| 2.   | Type installation command      | `pip install pandas` |
| 3.   | Wait till download completes   | —                    |
| 4.   | Use it in Python code          | `import pandas`      |

🧩 10 Important Python Modules with pip Commands

| No. | Module Name        | pip Installation Command     | Main Use / Function                                   | Simple Example                                             |
| --- | ------------------ | ---------------------------- | ----------------------------------------------------- | ---------------------------------------------------------- |
| 1.  | **numpy**          | `pip install numpy`          | For numerical and matrix calculations                 | `import numpy as np`<br>`a = np.array([1,2,3])`            |
| 2.  | **pandas**         | `pip install pandas`         | Data analysis and data manipulation                   | `import pandas as pd`<br>`df = pd.DataFrame()`             |
| 3.  | **matplotlib**     | `pip install matplotlib`     | For creating graphs and charts                        | `import matplotlib.pyplot as plt`                          |
| 4.  | **requests**       | `pip install requests`       | Used for sending HTTP requests to web servers         | `import requests`<br>`requests.get("https://example.com")` |
| 5.  | **openpyxl**       | `pip install openpyxl`       | For reading and writing Excel files                   | `from openpyxl import Workbook`                            |
| 6.  | **flask**          | `pip install flask`          | Lightweight web framework to make web apps            | `from flask import Flask`                                  |
| 7.  | **django**         | `pip install django`         | Full-stack web framework                              | `django-admin startproject mysite`                         |
| 8.  | **tkinter**        | *(Built-in, no pip needed)*  | For creating GUI (Graphical User Interface)           | `from tkinter import *`                                    |
| 9.  | **pygame**         | `pip install pygame`         | Used for making 2D games                              | `import pygame`                                            |
| 10. | **beautifulsoup4** | `pip install beautifulsoup4` | Used for web scraping (extracting data from websites) | `from bs4 import BeautifulSoup`                            |

""")

def Numpy_Module():
    show_section("🧩 Numpy_Module", """ 
🧮 NumPy Module — Complete Explanation (Exam Oriented)
📘 Definition

NumPy (Numerical Python) is a Python library used for numerical and scientific computing.
It provides support for large multi-dimensional arrays and mathematical operations to perform complex calculations efficiently.

✅ NumPy is the foundation of data science libraries like Pandas, Scikit-learn, Matplotlib, etc.

⚙️ Why NumPy?

| Feature         | Explanation                                                  |
| --------------- | ------------------------------------------------------------ |
| **Speed**       | Operations are faster than Python lists.                     |
| **Efficiency**  | Consumes less memory.                                        |
| **Convenience** | Supports broadcasting, vectorization, and matrix operations. |
| **Integration** | Works well with C, C++, and Fortran.                         |
                 
🧩 How to Install NumPy

To install the NumPy library, use the pip command in your terminal or command prompt:
                         "pip install numpy"
🧠 Importing NumPy

To use NumPy in your program:
    "import numpy as np" or ✅ np is a common alias used for NumPy.
    
🧱 Core Object: ndarray (N-Dimensional Array)

The main object in NumPy is the ndarray (N-dimensional array).
It stores elements of the same data type and allows vectorized operations.

Example:
import numpy as np

arr = np.array([1, 2, 3, 4])
print(arr)
                                             Output: [1 2 3 4]
🔢 Creating Arrays

| Function        | Description                     | Example              |
| --------------- | ------------------------------- | -------------------- |
| `np.array()`    | Create array from list or tuple | `np.array([1,2,3])`  |
| `np.zeros()`    | Creates array of zeros          | `np.zeros((2,3))`    |
| `np.ones()`     | Creates array of ones           | `np.ones((3,3))`     |
| `np.arange()`   | Creates array with range values | `np.arange(0,10,2)`  |
| `np.linspace()` | Creates evenly spaced numbers   | `np.linspace(0,1,5)` |
| `np.eye()`      | Creates identity matrix         | `np.eye(3)`          |

🔍 Array Attributes

| Attribute | Description        | Example     |
| --------- | ------------------ | ----------- |
| `ndim`    | Dimension of array | `arr.ndim`  |
| `shape`   | Rows × Columns     | `arr.shape` |
| `size`    | Total elements     | `arr.size`  |
| `dtype`   | Data type          | `arr.dtype` |

🔄 Array Operations

NumPy supports element-wise operations and broadcasting.

Example 1: Arithmetic Operations

import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a + b)  # Addition
print(a * b)  # Multiplication
print(a ** 2) # Power

Output
[5 7 9]
[ 4 10 18]
[1 4 9]

📊 Matrix and Mathematical Functions
                 
| Function                | Description               |
| ----------------------- | ------------------------- |
| `np.sum()`              | Sum of elements           |
| `np.mean()`             | Average value             |
| `np.median()`           | Median value              |
| `np.std()`              | Standard deviation        |
| `np.dot()`              | Matrix multiplication     |
| `np.sqrt()`             | Square root               |
| `np.max()` / `np.min()` | Maximum and minimum value |


                 Example 2: Matrix Operations   
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Matrix multiplication
result = np.dot(A, B)

# Element-wise sum
sum_result = A + B

print("Matrix Multiplication:\n", result)
print("Matrix Addition:\n", sum_result)

Output

Matrix Multiplication:
 [[19 22]
 [43 50]]
Matrix Addition:
 [[ 6  8]
 [10 12]]

📦 Reshaping and Slicing 
                 
| Operation    | Example            | Explanation              |
| ------------ | ------------------ | ------------------------ |
| **Reshape**  | `arr.reshape(2,3)` | Change array shape       |
| **Slicing**  | `arr[1:4]`         | Select range of elements |
| **Indexing** | `arr[0,1]`         | Access specific element  |
                
🧹 Useful Utility Functions

| Function                      | Description                   |
| ----------------------------- | ----------------------------- |
| `np.unique(arr)`              | Returns unique elements       |
| `np.sort(arr)`                | Sort array                    |
| `np.concatenate((a,b))`       | Combine arrays                |
| `np.vstack()` / `np.hstack()` | Stack vertically/horizontally |
| `np.random.rand()`            | Generate random values        |

🧾 Summary Table
    
| Concept      | Description                                |
| ------------ | ------------------------------------------ |
| Module Name  | NumPy                                      |
| Main Object  | ndarray                                    |
| Data Type    | Homogeneous                                |
| Installation | `pip install numpy`                        |
| Import       | `import numpy as np`                       |
| Major Use    | Numerical, Matrix & Scientific Computation |

🧠 Exam Tips

1. NumPy stands for Numerical Python.

2. ndarray is the core data structure.

3. Prefer vectorized operations instead of loops.

4. NumPy arrays are faster and memory-efficient compared to lists.

5. Learn np.arange(), np.reshape(), np.dot(), np.mean() — these are frequently asked in exams.

""")
    
def Pandas_Module():
    show_section("🧩 Pandas_Module", """ 

Definition of Pandas: -
                Pandas is a powerful, open-source Python library designed for data analysis,
                manipulation, and exploration.
                 
                It transforms raw, unstructured data into clean, organized, and meaningful 
                information through its intelligent data structures — Series and DataFrame.
                
                With Pandas, Python becomes as easy as Excel, yet as powerful as SQL
                — making it an essential tool for data science, machine learning, and business analytics. 

How to install Pandas:
                 To install pandas in your system, use pip (Python Package Installer):
                 pip install pandas

How to Check Pandas Are installed or not:

                    import pandas as pd
                    print(pd.__version__)

🧠 Why We Use Pandas
                 
| Purpose             | Description                                          |
| ------------------- | ---------------------------------------------------- |
| Data Cleaning       | Remove missing, duplicate, or invalid data           |
| Data Analysis       | Perform mathematical and statistical operations      |
| Data Transformation | Convert or reshape data                              |
| Data Visualization  | Easily integrate with libraries like Matplotlib      |
| Data Import/Export  | Read and write data from CSV, Excel, JSON, SQL, etc. |

🧱 Main Data Structures in Pandas
                 
| Data Structure           | Dimension | Description                                         | Example             |
| ------------------------ | --------- | --------------------------------------------------- | ------------------- |
| **Series**               | 1D        | Like a column in Excel                              | `[10, 20, 30]`      |
| **DataFrame**            | 2D        | Like an Excel sheet (rows & columns)                | `[[1,2,3],[4,5,6]]` |
| **Panel** *(deprecated)* | 3D        | Used for 3D data (replaced by MultiIndex DataFrame) | -                   |

🔁 Flowchart of Pandas Data Handling

          ┌──────────────────────────┐
          │   Import Pandas Library  │
          └────────────┬─────────────┘
                       │
                       ▼
          ┌──────────────────────────┐
          │   Load Dataset (CSV,     │
          │   Excel, SQL, JSON etc.) │
          └────────────┬─────────────┘
                       │
                       ▼
          ┌──────────────────────────┐
          │   Clean Data (Remove,    │
          │   Fill Missing Values)   │
          └────────────┬─────────────┘
                       │
                       ▼
          ┌──────────────────────────┐
          │   Analyze / Transform     │
          │   (Group, Sort, Filter)   │
          └────────────┬─────────────┘
                       │
                       ▼
          ┌──────────────────────────┐
          │   Visualize / Export     │
          │   (Graphs or Save File)  │
          └──────────────────────────┘

🧩 Important Functions of Pandas
            
| Function           | Description             | Example                   |
| ------------------ | ----------------------- | ------------------------- |
| `pd.read_csv()`    | Read CSV file           | `pd.read_csv("data.csv")` |
| `df.head()`        | Show first 5 rows       | `df.head()`               |
| `df.tail()`        | Show last 5 rows        | `df.tail()`               |
| `df.info()`        | Show info of DataFrame  | `df.info()`               |
| `df.describe()`    | Show statistics summary | `df.describe()`           |
| `df['col']`        | Select one column       | `df['Name']`              |
| `df.iloc[0]`       | Access row by index     | `df.iloc[0]`              |
| `df.sort_values()` | Sort data               | `df.sort_values('Age')`   |
| `df.dropna()`      | Remove missing values   | `df.dropna()`             |
| `df.fillna()`      | Fill missing values     | `df.fillna(0)`            |
| `df.to_csv()`      | Export data to CSV      | `df.to_csv('output.csv')` |

Example Of Creating Series:

import pandas as pd

data = [10, 20, 30, 40]
s = pd.Series(data)
print(s)

""")

def system_Module():
    show_section("🧩 System_Module", r""" 

1. INTRODUCTION / DEFINITION

    The sys module in Python is a built-in module that provides access to variables, functions, 
    and tools that interact with the Python interpreter and the underlying operating system.

It allows you to control:

        1. Interpreter behavior
        2. Command-line arguments
        3. Module search paths
        4. Standard input/output/error
        5. Program exit
        5. System information
                
2. HOW TO IMPORT
                 import sys

⭐ 3. COMPLETE TABLE OF IMPORTANT sys MODULE FEATURES
A) SYSTEM INFORMATION
                 
| Feature              | Type     | Description                         |
| -------------------- | -------- | ----------------------------------- |
| `sys.version`        | str      | Python version with build info      |
| `sys.version_info`   | tuple    | Major, minor, micro version numbers |
| `sys.platform`       | str      | OS platform (win32, linux, darwin)  |
| `sys.maxsize`        | int      | Maximum integer size                |
| `sys.getsizeof(obj)` | function | Size of an object in bytes          |
| `sys.hexversion`     | int      | Numeric Python version              |
| `sys.api_version`    | int      | C API version                       |

B) COMMAND-LINE ARGUMENTS
                 
| Feature       | Type | Description                   |
| ------------- | ---- | ----------------------------- |
| `sys.argv`    | list | Stores command-line arguments |
| `sys.argv[0]` | str  | Script name                   |
| `sys.argv[n]` | str  | Arguments                     |

C) PROGRAM CONTROL
                 
| Feature                    | Type     | Description              |
| -------------------------- | -------- | ------------------------ |
| `sys.exit([code])`         | function | Terminates program       |
| `sys.setrecursionlimit(n)` | function | Sets recursion limit     |
| `sys.getrecursionlimit()`  | function | Returns recursion limit  |
| `sys.exc_info()`           | function | Exception details        |
| `sys.getdefaultencoding()` | function | Returns default encoding |

D) INPUT / OUTPUT HANDLING
                 
| Feature                | Type        | Description            |
| ---------------------- | ----------- | ---------------------- |
| `sys.stdin`            | file object | Standard input stream  |
| `sys.stdout`           | file object | Standard output stream |
| `sys.stderr`           | file object | Standard error stream  |
| `sys.stdout.write()`   | method      | Write without newline  |
| `sys.stdin.readline()` | method      | Read one line          |

E) MODULE SEARCH PATH & IMPORT CONTROL
            
| Feature                     | Type   | Description                   |
| --------------------------- | ------ | ----------------------------- |
| `sys.path`                  | list   | Directories for module search |
| `sys.path.append("folder")` | method | Add a new path                |
| `sys.modules`               | dict   | Cache of all imported modules |

F) MEMORY & PERFORMANCE
                 
| Feature                    | Type     | Description               |
| -------------------------- | -------- | ------------------------- |
| `sys.getsizeof(obj)`       | function | Memory used by object     |
| `sys.getallocatedblocks()` | function | Memory blocks allocated   |
| `sys.setswitchinterval(t)` | function | Thread switching interval |
| `sys.getswitchinterval()`  | function | Returns interval          |

A) System Info Examples
1. Print Python version
    
    import sys
    print("Python Version:", sys.version)
                 
                 output: - 3.12.1 (tags/v3.12.1) [MSC v.1936 64 bit (AMD64)]

2. PROGRAM 2 — Print Operating System Platform
    
    import sys
    print(sys.platform)
 
                 output: win32

3. PROGRAM 3 — Maximum Integer Size

    import sys
    print(sys.maxsize)

                 output: 9223372036854775807
4. PROGRAM 4 — Size of an Object
    
    import sys
    x = 100
    print(sys.getsizeof(x))
                 
                 output: 28

5. PROGRAM 5 — Command-Line Arguments
            
    import sys

    print("Arguments:", sys.argv)
    Run in terminal:  python test.py hello 25
                    
                 output: Arguments: ['test.py', 'hello', '25']
6. PROGRAM 6 — sys.exit()

    import sys

    print("Before exit")
    sys.exit()
    print("After exit")   # will not execute

                    output: Before exit
                
7. PROGRAM 7 — Print Module Search Paths
                 
    import sys
    for p in sys.path:
        print(p)

            OUTPUT (example): C:\Python312\
            C:\Python312\Lib
            C:\Users\Akash\Desktop
            ...
8. PROGRAM 8 — Add a Custom Path   
            
    import sys
    sys.path.append("C:/MyModules")
    print("New Path Added!")

        OUTPUT: New Path Added!

9. PROGRAM 9 — Reading Using sys.stdin
    (Run in terminal)
                 
import sys

name = sys.stdin.readline()
print("You typed:", name)
                
output: Arshad
You typed: Arshad
                 
10. PROGRAM 10 — Display Loaded Modules [module enterd in your current working file...]
                 
    import sys
    print(list(sys.modules.keys())[:10])

                 output: ['_frozen_importlib', '_warnings', 'sys', 'builtins', '_io', 
                           'zipimport', 'encodings', 'codecs', 'abc', 'site']
                 

⭐ COMPLETE PROJECT PROGRAM USING ALL MAIN sys FEATURES [let's revise]
                 
import sys

print("----- SYSTEM INFORMATION -----")
print("Python Version :", sys.version)
print("Platform       :", sys.platform)
print("Max Size       :", sys.maxsize)

print("\n----- MEMORY USAGE -----")
data = [1, 2, 3, 4, 5]
print("Size of list:", sys.getsizeof(data))

print("\n----- MODULE PATHS -----")
for p in sys.path:
    print(">", p)

print("\n----- COMMAND LINE ARGUMENTS -----")
print(sys.argv)

print("\nExiting program...")
sys.exit()

output: ----- SYSTEM INFORMATION -----
Python Version : 3.12.1 (tags/v3.12.1)
Platform       : win32
Max Size       : 9223372036854775807

----- MEMORY USAGE -----
Size of list: 76

----- MODULE PATHS -----
> C:\Python312\
> C:\Python312\Lib
> C:\Users\Arshad\Desktop
...

----- COMMAND LINE ARGUMENTS -----
['myfile.py']

Exiting program...

                 
""")

def Openpyxl_module():
    show_section("🧩 Openpyxl_module", r"""  

What is openpyxl? (definition)

        openpyxl is a pure-Python library for reading, writing and modifying Microsoft Excel 2007+ 
        files (.xlsx). It exposes Excel concepts (workbooks, worksheets, cells, styles, charts, images, 
        formulas, named ranges, etc.) as Python objects so you can automate and programmatically
        manipulate spreadsheets.

Why it’s important (importance — short)

1. Automates repetitive Excel work — replace manual editing with scripts.
2. Bridges Python and Excel — use Python’s data-processing power on spreadsheets while keeping Excel file format.
3. Fine-grained control — unlike pandas which treats sheets as tables, openpyxl edits layout, styling, charts, images and formulas.
4. Cross-platform and dependency-light — works wherever Python runs (no Excel installation required).
5. Great for production scripts that must read/write editable spreadsheets, generate reports, or prepare templates.

Where it helps — practical use cases

1. enerating formatted reports (headers, fonts, colors, totals, charts) for non-technical stakeholders.
2. Filling Excel templates (invoices, certificates, forms) automatically with data.
3. Reading and validating complex Excel workbooks (multiple sheets, merged cells, named ranges).
4. Adding charts and images to exported data reports.
5. Integrating Excel files into ETL pipelines where you need to preserve formatting.
6. Creating test inputs/outputs for QA teams who use Excel.
7. Lightweight Excel automation on servers where MS Excel is unavailable.

Step-by-step: typical openpyxl workflow (high level)

            Install
            pip install openpyxl

Decide objective

1. Read data? (consider pandas.read_excel if you only need tables)
2. Edit formatting, charts, images, formulas? choose openpyxl.
3. Load or create workbook

Create: wb = Workbook()
Load existing: wb = load_workbook("file.xlsx")
Select sheet(s)
ws = wb.active or ws = wb["SheetName"]
                 
Read & write cells
                 
1. Read: value = ws["A1"].value or ws.cell(row=2, column=3).value
2. Write: ws["A1"] = "Hello"
                 
Bulk operations
                 
1. Append rows: ws.append([...])
2. Use iter_rows(..., values_only=True) to loop efficiently.
3. Formatting & styles
4. Fonts, fills, alignment, borders: from openpyxl.styles import Font, PatternFill, Alignment
5. Merge/unmerge, column widths, row heights.

Advanced features

1. Formulas: write ws["B2"] = "=SUM(B1:B10)" (Excel recalculates when opened).
2. Charts: create BarChart, LineChart and insert into sheet.
3. Images: from openpyxl.drawing.image import Image and ws.add_image(img, "C5").
4. Data validation, conditional formatting, comments, hyperlinks, named ranges.

Performance & safety

1. For large read-only files use load_workbook(..., read_only=True) and iterate rows (memory efficient).
2. For large writes, use write_only=True mode to stream out rows.
3. Beware: openpyxl can’t open old .xls or .xlsb files — convert or use xlrd/pyxlsb where required.

Save workbook

wb.save("out.xlsx")
                 
When not to use openpyxl
                 
1. Purely tabular data analysis (no formatting): use pandas for speed and convenience.
2. Need to run Excel macros or control Excel UI: use pywin32/win32com (Windows + Excel installed).

Working with .xlsb (binary) files: use pyxlsb to read.
""")

def Methods_In_Openpyxl():
    show_section("🧩 Methods_In_Openpyxl", r"""   

1. WORKBOOK METHOD

| Feature             | Method                | Example                                 |
| ------------------- | --------------------- | --------------------------------------- |
| Create new workbook | `Workbook()`          | `wb = Workbook()`                       |
| Load existing file  | `load_workbook()`     | `wb = load_workbook("file.xlsx")`       |
| Save workbook       | `wb.save()`           | `wb.save("out.xlsx")`                   |
| List sheets         | `wb.sheetnames`       | `print(wb.sheetnames)`                  |
| Create sheet        | `wb.create_sheet()`   | `wb.create_sheet("Sales")`              |
| Remove sheet        | `del wb[sheet]`       | `del wb["Sheet"]`                       |
| Copy sheet          | `wb.copy_worksheet()` | `new = wb.copy_worksheet(wb["Sheet1"])` |

Example
                    from openpyxl import Workbook, load_workbook

                        wb = Workbook()
                        wb.create_sheet("Data")
                        del wb["Sheet"]
                        wb.save("example.xlsx")

2. WORKSHEET METHODS
                    
| Feature             | Method           | Example                      |
| ------------------- | ---------------- | ---------------------------- |
| Access active sheet | `wb.active`      | `ws = wb.active`             |
| Access by name      | `wb["Sheet1"]`   | `ws = wb["Data"]`            |
| Write data          | `ws["A1"]=...`   | `ws["A1"] = "Hello"`         |
| Read data           | `ws["A1"].value` | `print(ws["A1"].value)`      |
| Append row          | `ws.append()`    | `ws.append(["Name", "Age"])` |
| Iterate rows        | `ws.iter_rows()` | `for row in ws.iter_rows():` |
| Iterate cols        | `ws.iter_cols()` | `for col in ws.iter_cols():` |
| Max row/col         | `ws.max_row`     | `print(ws.max_row)`          |

Example
                    ws.append(["Name", "Marks"])
                    ws.append(["Arshad", 90])

                    for row in ws.iter_rows(values_only=True):
                        print(row)

3. CELL METHODS

| Feature   | Method              | Example                     |
| --------- | ------------------- | --------------------------- |
| Access    | `ws.cell(row, col)` | `c = ws.cell(1,1)`          |
| Set value | `c.value = ...`     | `ws.cell(1,1).value = "Hi"` |
| Get value | `c.value`           | `print(c.value)`            |
| Data type | `c.data_type`       | `print(c.data_type)`        |

Examples: 
                    c = ws.cell(2, 1)
                    c.value = "Openpyxl Cell"
                    print(c.value)

4. ROW & COLUMN METHODS
                    
| Feature          | Method                            | Example                                |
| ---------------- | --------------------------------- | -------------------------------------- |
| Set column width | `ws.column_dimensions["A"].width` | `ws.column_dimensions["A"].width = 25` |
| Set row height   | `ws.row_dimensions[1].height`     | `ws.row_dimensions[1].height = 30`     |
| Insert cols      | `ws.insert_cols()`                | `ws.insert_cols(2)`                    |
| Insert rows      | `ws.insert_rows()`                | `ws.insert_rows(1)`                    |
| Delete cols      | `ws.delete_cols()`                | `ws.delete_cols(3)`                    |
| Delete rows      | `ws.delete_rows()`                | `ws.delete_rows(2)`                    |

Examples: 
                    ws.insert_rows(1)
                    ws.column_dimensions["A"].width = 20
                    ws.row_dimensions[1].height = 25

5. STYLES & FORMATTING

| Style     | Method             | Example                                  |
| --------- | ------------------ | ---------------------------------------- |
| Font      | `Font()`           | `Font(bold=True, color="FF0000")`        |
| Fill      | `PatternFill()`    | `PatternFill("solid", fgColor="FFFF00")` |
| Alignment | `Alignment()`      | `Alignment(horizontal="center")`         |
| Border    | `Border(), Side()` | `Border(left=Side(style="thin"))`        |

Examples: 
                    from openpyxl.styles import Font, PatternFill, Alignment

                    ws["A1"].font = Font(size=14, bold=True, color="FF0000")
                    ws["A1"].alignment = Alignment(horizontal="center")
                    ws["A1"].fill = PatternFill("solid", fgColor="FFFF00")

6. FORMULAS

1. Math & Arithmetic Formulas
    
| Formula              | Meaning        | Python Example                |
| -------------------- | -------------- | ----------------------------- |
| `=SUM()`             | Sum            | `ws["A5"]="=SUM(A1:A4)"`      |
| `=AVERAGE()`         | Average        | `ws["B1"]="=AVERAGE(B2:B10)"` |
| `=MAX()`             | Maximum        | `ws["C1"]="=MAX(C2:C20)"`     |
| `=MIN()`             | Minimum        | `ws["D1"]="=MIN(D2:D20)"`     |
| `=PRODUCT()`         | Multiply range | `ws["E1"]="=PRODUCT(E2:E5)"`  |
| `=ROUND(value, num)` | Round          | `ws["F1"]='=ROUND(F2,2)'`     |
| `=ROUNDUP()`         | Round up       | `ws["A1"]='=ROUNDUP(A2,0)'`   |
| `=ROUNDDOWN()`       | Round down     | `ws["A1"]='=ROUNDDOWN(A2,0)'` |
| `=ABS()`             | Absolute value | `ws["A1"]='=ABS(A2)'`         |
| `=POWER(a,b)`        | a^b            | `ws["A1"]='=POWER(A2,3)'`     |

2. Logical Functions

| Formula                  | Meaning                     | Python Example                        |
| ------------------------ | --------------------------- | ------------------------------------- |
| `=IF(cond, true, false)` | Logical if                  | `ws["A1"]='=IF(B1>50,"Pass","Fail")'` |
| `=AND()`                 | All conditions true         | `ws["A1"]='=AND(A1>10, B1<5)'`        |
| `=OR()`                  | Any condition true          | `ws["A1"]='=OR(A1=10, B1=20)'`        |
| `=NOT()`                 | Negation                    | `ws["A1"]='=NOT(A2>10)'`              |
| `=IFERROR()`             | Return alternative if error | `ws["A1"]='=IFERROR(A2/B2,0)'`        |

3. Lookup & Reference
                    
| Formula       | Meaning                 | Python Example                           |
| ------------- | ----------------------- | ---------------------------------------- |
| `=VLOOKUP()`  | Vertical lookup         | `ws["A1"]='=VLOOKUP(D2,A2:B10,2,FALSE)'` |
| `=HLOOKUP()`  | Horizontal lookup       | `ws["A1"]='=HLOOKUP(E1,A1:Z2,2,FALSE)'`  |
| `=XLOOKUP()`  | Modern lookup           | `ws["A1"]='=XLOOKUP(D2,A2:A10,B2:B10)'`  |
| `=INDEX()`    | Return value of row/col | `ws["A1"]='=INDEX(A2:A10,5)'`            |
| `=MATCH()`    | Find position           | `ws["A1"]='=MATCH("Apple",A1:A20,0)'`    |
| `=OFFSET()`   | Dynamic reference       | `ws["A1"]='=OFFSET(A1,2,1)'`             |
| `=INDIRECT()` | Reference from text     | `ws["A1"]='=INDIRECT("B"&2)'`            |

4. Text Formulas
                
| Formula              | Meaning             | Python Example                         |
| -------------------- | ------------------- | -------------------------------------- |
| `=CONCAT()`          | Join text           | `ws["A1"]='=CONCAT(B1," ",C1)'`        |
| `=TEXTJOIN()`        | Join with delimiter | `ws["A1"]='=TEXTJOIN("-",TRUE,A1:A5)'` |
| `=LEFT(text,n)`      | Left substring      | `ws["A1"]='=LEFT(B1,3)'`               |
| `=RIGHT(text,n)`     | Right substring     | `ws["A1"]='=RIGHT(B1,2)'`              |
| `=MID(text,start,n)` | Middle substring    | `ws["A1"]='=MID(C1,2,4)'`              |
| `=LEN()`             | Length              | `ws["A1"]='=LEN(B1)'`                  |
| `=LOWER()`           | lowercase           | `ws["A1"]='=LOWER(B1)'`                |
| `=UPPER()`           | uppercase           | `ws["A1"]='=UPPER(B1)'`                |
| `=TRIM()`            | Remove extra spaces | `ws["A1"]='=TRIM(B1)'`                 |
| `=REPLACE()`         | Replace characters  | `ws["A1"]='=REPLACE(A1,1,3,"XYZ")'`    |

5. Date & Time Formulas

| Formula                   | Meaning             | Python Example                   |
| ------------------------- | ------------------- | -------------------------------- |
| `=TODAY()`                | Current date        | `ws["A1"]="=TODAY()"`            |
| `=NOW()`                  | Date + time         | `ws["A1"]="=NOW()"`              |
| `=DATE(y,m,d)`            | Create date         | `ws["A1"]="=DATE(2025,1,1)"`     |
| `=DATEDIF(start,end,"D")` | Days between        | `ws["A1"]='=DATEDIF(A1,B1,"D")'` |
| `=YEAR()`                 | Year                | `ws["A1"]='=YEAR(A2)'`           |
| `=MONTH()`                | Month               | `ws["A1"]='=MONTH(A2)'`          |
| `=DAY()`                  | Day                 | `ws["A1"]='=DAY(A2)'`            |
| `=WEEKDAY()`              | Weekday number      | `ws["A1"]='=WEEKDAY(A2)'`        |
| `=EDATE(start, months)`   | Add/subtract months | `ws["A1"]='=EDATE(A2,5)'`        |

6. Statistical Formulas

| Formula                     | Meaning             | Python Example                             |
| --------------------------- | ------------------- | ------------------------------------------ |
| `=COUNT()`                  | Count numbers       | `ws["A1"]='=COUNT(A1:A20)'`                |
| `=COUNTA()`                 | Count non-empty     | `ws["A1"]='=COUNTA(A1:A20)'`               |
| `=COUNTIF(range, criteria)` | Conditional count   | `ws["A1"]='=COUNTIF(A1:A10,">10")'`        |
| `=COUNTIFS()`               | Multi-condition     | `ws["A1"]='=COUNTIFS(A:A,">10",B:B,"<5")'` |
| `=AVERAGEIF()`              | Conditional average | `ws["A1"]='=AVERAGEIF(A1:A10,">10")'`      |
| `=MEDIAN()`                 | Middle value        | `ws["A1"]='=MEDIAN(A1:A10)'`               |
| `=MODE()`                   | Most frequent       | `ws["A1"]='=MODE(A1:A10)'`                 |
| `=STDEV()`                  | Standard deviation  | `ws["A1"]='=STDEV(A1:A10)'`                |

7. Financial Formulas

| Formula  | Meaning                 | Python Example                      |
| -------- | ----------------------- | ----------------------------------- |
| `=PMT()` | Loan EMI                | `ws["A1"]='=PMT(0.05/12,60,20000)'` |
| `=FV()`  | Future value            | `ws["A1"]='=FV(0.05,10,-1000)'`     |
| `=PV()`  | Present value           | `ws["A1"]='=PV(0.04,5,1000)'`       |
| `=NPV()` | Net present value       | `ws["A1"]='=NPV(0.1,A2:A6)'`        |
| `=IRR()` | Internal rate of return | `ws["A1"]='=IRR(A2:A10)'`           |
 
8. Engineering Formulas

| Formula      | Meaning          | Python Example                |
| ------------ | ---------------- | ----------------------------- |
| `=BIN2DEC()` | Binary → Decimal | `ws["A1"]='=BIN2DEC("1010")'` |
| `=DEC2BIN()` | Decimal → Binary | `ws["A1"]='=DEC2BIN(10)'`     |
| `=HEX2DEC()` | Hex → Decimal    | `ws["A1"]='=HEX2DEC("A2")'`   |

9. Database Functions   

| Formula       | Meaning    | Python Example                               |
| ------------- | ---------- | -------------------------------------------- |
| `=DSUM()`     | DB sum     | `ws["A1"]='=DSUM(A1:C10,"Salary",E1:F2)'`    |
| `=DCOUNT()`   | DB count   | `ws["A1"]='=DCOUNT(A1:C10,"Age",E1:F2)'`     |
| `=DAVERAGE()` | DB average | `ws["A1"]='=DAVERAGE(A1:C10,"Marks",E1:F2)'` |

10. Array Formulas (Modern Excel)
    Note: These work if user opens file in Excel 365/2021.

| Formula                   | Meaning          | Python Example                         |
| ------------------------- | ---------------- | -------------------------------------- |
| `=UNIQUE(range)`          | Unique values    | `ws["A1"]='=UNIQUE(B1:B20)'`           |
| `=SORT(range)`            | Sort             | `ws["A1"]='=SORT(A1:A20)'`             |
| `=FILTER(range,criteria)` | Filter           | `ws["A1"]='=FILTER(A1:B20,B1:B20>50)'` |
| `=SEQUENCE(n)`            | Sequence numbers | `ws["A1"]='=SEQUENCE(10)'`             |
| `=TRANSPOSE(range)`       | Rows ↔ Columns   | `ws["A1"]='=TRANSPOSE(A1:D1)'`         |

Python Template to Apply ANY Formula
                    
                    from openpyxl import Workbook

                        wb = Workbook()
                        ws = wb.active

                        ws["A1"] = 10
                        ws["A2"] = 20
                        ws["A3"] = "=SUM(A1:A2)"   # write formula

                        wb.save("formulas.xlsx")

""")

# -*- coding: utf-8 -*-
"""
Final, complete and error-free Main Menu + Project Menu system
Author: (yours) - replace placeholders with actual content as needed
Requirements: Python 3.10+ (for match/case), colorama (pip install colorama)
"""

# -------------------------
# Utility helpers
# -------------------------
def clear_screen():
    """Clear terminal screen cross-platform."""
    os.system("cls" if os.name == "nt" else "clear")

def pause(msg="Press ENTER to continue..."):
    """Pause and wait for user to press Enter."""
    try:
        input(Fore.GREEN + msg)
    except EOFError:
        pass



def _placeholder_section(title):
    """Generic placeholder for all topic functions."""
    clear_screen()
    print(Fore.CYAN + "=" * 80)
    print(Fore.LIGHTYELLOW_EX + f" {title} ".center(80))
    print(Fore.CYAN + "=" * 80)
    print(Fore.WHITE + "\nThis section is a placeholder. Add your detailed notes / code here.\n")
    pause()

# -------------------------
# Project functions (10)
# -------------------------
def run_project_1():
    clear_screen()
    print("="*100)
    print("                     🔢 PROJECT 1 : PROFESSIONAL SCIENTIFIC CALCULATOR")
    print("="*100)

    print("""
This project demonstrates how to build a fully working Scientific Calculator using Python.

✨ Features Included:
-------------------------------------------------
✔ Addition, Subtraction, Multiplication, Division  
✔ Square root, Power (xʸ)  
✔ Trigonometric functions (sin, cos, tan)  
✔ Logarithmic functions (log10, ln)  
✔ Factorial  
✔ Constants π and e  
✔ Clear Output  
✔ User-friendly Menu System

Below is the complete code of the calculator:
-------------------------------------------------
""")

    # ==== Show code without running ====
    calculator_code = r'''
import os
import math

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def header(title="SCIENTIFIC CALCULATOR"):
    clear()
    print("══════════════════════════════════════════")
    print(f"       🔬  {title}  🔬")
    print("══════════════════════════════════════════\n")

def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b

def div(a, b):
    if b == 0:
        return "❌ Cannot divide by ZERO!"
    return a / b

def power(a, b): return math.pow(a, b)
def root(a): return math.sqrt(a)
def sin(x): return math.sin(math.radians(x))
def cos(x): return math.cos(math.radians(x))
def tan(x): return math.tan(math.radians(x))
def log10(x): return math.log10(x)
def ln(x): return math.log(x)
def factorial(n): return math.factorial(n)

PI = math.pi
E  = math.e

def basic_menu():
    while True:
        header("BASIC OPERATIONS")
        print("""
1. Addition
2. Subtraction
3. Multiplication
4. Division
0. Return to Main Menu
""")
        ch = input("Choose an option: ")

        if ch == "0": return

        if ch not in ["1","2","3","4"]:
            input("\nInvalid choice! Press Enter...")
            continue

        try:
            a = float(input("Enter 1st number: "))
            b = float(input("Enter 2nd number: "))
        except:
            input("\nInvalid number! Press Enter...")
            continue

        if ch == "1": result = add(a,b)
        elif ch == "2": result = sub(a,b)
        elif ch == "3": result = mul(a,b)
        elif ch == "4": result = div(a,b)

        print("\nRESULT =", result)
        input("\nPress Enter...")

def scientific_menu():
    while True:
        header("SCIENTIFIC FUNCTIONS")
        print("""
1. Power (x^y)
2. Square Root
3. sin(x°)
4. cos(x°)
5. tan(x°)
6. log10(x)
7. ln(x)
8. Factorial
9. π
10. e
0. Return to Main Menu
""")
        ch = input("Choose an option: ")

        if ch == "0": return

        if ch == "9": 
            print("\nπ =", PI)
            input("\nPress Enter...")
            continue
        if ch == "10": 
            print("\n e =", E)
            input("\nPress Enter...")
            continue

        if ch not in ["1","2","3","4","5","6","7","8"]:
            input("\nInvalid choice! Press Enter...")
            continue

        try:
            x = float(input("Enter number: "))
        except:
            input("\nInvalid number! Press Enter...")
            continue

        if ch == "1":
            y = float(input("Enter power: "))
            result = power(x,y)
        elif ch == "2": result = root(x)
        elif ch == "3": result = sin(x)
        elif ch == "4": result = cos(x)
        elif ch == "5": result = tan(x)
        elif ch == "6": result = log10(x)
        elif ch == "7": result = ln(x)
        elif ch == "8":
            if x < 0 or int(x) != x:
                input("\nFactorial only for positive integers! Enter...")
                continue
            result = factorial(int(x))

        print("\nRESULT =", result)
        input("\nPress Enter...")

def main_menu():
    while True:
        header("MAIN MENU")
        print("""
1. Basic Calculator
2. Scientific Calculator
0. Exit
""")
        ch = input("Choose an option: ")

        if ch == "1": basic_menu()
        elif ch == "2": scientific_menu()
        elif ch == "0":
            header("EXIT")
            print("Thanks for using Scientific Calculator!")
            break
        else:
            input("\nInvalid choice! Press Enter...")

main_menu()
'''

    print(calculator_code)
    print("\n" + "="*100)
    input("Press ENTER to go back to Projects Menu...")


def run_project_2():
    _placeholder_section("Project 2 - Number Guessing Game (Placeholder)")

def run_project_3():
    _placeholder_section("Project 3 - Password Generator (Placeholder)")

def run_project_4():
    _placeholder_section("Project 4 - To-Do List App (Placeholder)")

def run_project_5():
    _placeholder_section("Project 5 - Student Management System (Placeholder)")

def run_project_6():
    _placeholder_section("Project 6 - Contact Book (Placeholder)")

def run_project_7():
    _placeholder_section("Project 7 - Rock-Paper-Scissors (Placeholder)")

def run_project_8():
    _placeholder_section("Project 8 - Quiz Application (Placeholder)")

def run_project_9():
    _placeholder_section("Project 9 - File Encryption/Decryption (Placeholder)")

def run_project_10():
    _placeholder_section("Project 10 - Weather Info App (Placeholder)")

# -------------------------
# Project menu
# -------------------------
def project_menu():
    while True:
        clear_screen()
        print(Fore.CYAN + "=" * 70)
        print(Fore.LIGHTGREEN_EX + " PROJECTS SECTION ".center(70))
        print(Fore.CYAN + "=" * 70)
        print(Fore.GREEN + """
 1.  Project 1  - Calculator
 2.  Project 2  - Number Guessing Game
 3.  Project 3  - Password Generator
 4.  Project 4  - To-Do List App
 5.  Project 5  - Student Management System
 6.  Project 6  - Contact Book
 7.  Project 7  - Rock-Paper-Scissors Game
 8.  Project 8  - Quiz Application
 9.  Project 9  - File Encryption / Decryption
10.  Project 10 - Weather Info App (Dummy)

 0.  Return to Main Menu
""")
        choice = input(Fore.CYAN + "Enter your choice (0-10): ").strip()

        match choice:
            case '1': run_project_1()
            case '2': run_project_2()
            case '3': run_project_3()
            case '4': run_project_4()
            case '5': run_project_5()
            case '6': run_project_6()
            case '7': run_project_7()
            case '8': run_project_8()
            case '9': run_project_9()
            case '10': run_project_10()
            case '0':
                print(Fore.LIGHTMAGENTA_EX + "\nReturning to Main Menu...")
                time.sleep(0.35)
                return
            case _:
                print(Fore.RED + "\nInvalid choice! Please enter a number between 0-10.")
                time.sleep(0.6)
        pause()

# -------------------------
# All topic functions used in the main menu (stubs)
# -------------------------
# Define a helper list of (function_name, display_title) to create stubs cleanly.
_topic_functions = {
    "intro_python": "Introduction to Python",
    "Highlights": "Highlights of Python",
    "datatype": "Datatypes",
    "variables": "Variables",
    "strings": "Strings",
    "string_methods": "Methods in Strings",
    "lists": "List",
    "list_methods": "Methods in List",
    "dictionary": "Dictionary",
    "dict_methods": "Methods in Dictionary",
    "set_concept": "Set",
    "set_methods": "Methods in Sets",
    "conditional": "Conditional Statements",
    "if_else": "If-Else",
    "if_elif_else": "If-Elif-Else",
    "while_loop": "While Loop",
    "for_loop": "For Loop",
    "Methods_for_loop": "Methods in For Loop",
    "file_handling": "File Handling",
    "Methods_File_Handling": "Methods of File Handling",
    "exception_handling": "Exception Handling",
    "oops_concept": "Concept of OOPs",
    "class_object": "Concept of Class",
    "Concept_of_Object": "Concept of Object",
    "Attribute_of_object": "Attribute of Object",
    "Concept_of_Encapsulation": "Concept of Encapsulation",
    "Concept_of_Inheritance": "Concept of Inheritance",
    "Concept_of_Polymorphism": "Concept of Polymorphism",
    "Concept_of_Abstraction": "Concept of Abstraction",
    "Additional_OOP_Utilities": "Additional OOP Utilities",
    "Modules_and_Pip": "Modules and Pip",
    "Pandas_Module": "Pandas Module",
    "system_Module": "Sys Module",
    "Numpy_Module": "Numpy Module",

    # 🔥 FIXED PART
    "Openpyxl_module": "Openpyxl Module",
    "Methods_In_Openpyxl": "Methods in Openpyxl"
}

# Create stub functions dynamically so all names exist and are safe to call.
for fn_name, title in _topic_functions.items():
    # if function already exists, skip (defensive)
    if fn_name in globals():
        continue
    globals()[fn_name] = (lambda t=title: _placeholder_section(t))

# -------------------------
# Main menu
# -------------------------
def main_menu():
    while True:
        clear_screen()
        print(Fore.CYAN + "=" * 100)
        print(Fore.LIGHTYELLOW_EX + " PYTHON CONCEPT EXPLORER ".center(100))
        print(Fore.CYAN + "=" * 100)

        print(Fore.GREEN + """
--------------------------------------------------------------------------------------------------------------------------------------------
  1. Introduction to Python         |  12. Methods in Sets               |  23. Concept of Class              |  34. Numpy Module         |
  2. Highlights of Python           |  13. Conditional Statements        |  24. Concept of Object             |  35. Openpyxl module      |
  3. Datatypes                      |  14. If-Else                       |  25. Attribute of Object           |  36. Methods In Openpyxl  |
  4. Variables                      |  15. If-Elif-Else                  |  26. Concept of Encapsulation      |  37. Projects             |
  5. Strings                        |  16. While Loop                    |  27. Concept of Inheritance        |  38. Exit                 |
  6. Methods in Strings             |  17. For Loop                      |  28. Concept of Polymorphism       |                           |
  7. List                           |  18. Methods in For Loop           |  29. Concept of Abstraction        |                           |
  8. Methods in List                |  19. File Handling                 |  30. Additional OOP Utilities      |                           |
  9. Dictionary                     |  20. Methods of File Handling      |  31. Modules and Pip               |                           |
 10. Methods in Dictionary          |  21. Exception Handling            |  32. Pandas Module                 |                           |
 11. Set                            |  22. Concept of OOPs               |  33. Sys Module                    |                           |
---------------------------------------------------------------------------------------------------------------------------------------------
""")
        choice = input(Fore.CYAN + "Enter your choice (1-38): ").strip()

        match choice:
            case '1': intro_python()
            case '2': Highlights()
            case '3': datatype()
            case '4': variables()
            case '5': strings()
            case '6': string_methods()
            case '7': lists()
            case '8': list_methods()
            case '9': dictionary()
            case '10': dict_methods()
            case '11': set_concept()
            case '12': set_methods()
            case '13': conditional()
            case '14': if_else()
            case '15': if_elif_else()
            case '16': while_loop()
            case '17': for_loop()
            case '18': Methods_for_loop()
            case '19': file_handling()
            case '20': Methods_File_Handling()
            case '21': exception_handling()
            case '22': oops_concept()
            case '23': class_object()
            case '24': Concept_of_Object()
            case '25': Attribute_of_object()
            case '26': Concept_of_Encapsulation()
            case '27': Concept_of_Inheritance()
            case '28': Concept_of_Polymorphism()
            case '29': Concept_of_Abstraction()
            case '30': Additional_OOP_Utilities()
            case '31': Modules_and_Pip()
            case '32': Pandas_Module()
            case '33': system_Module()
            case '34': Numpy_Module()
            case '35': Openpyxl_module()
            case '36': Methods_In_Openpyxl()
            case '37':
                project_menu()
            case '38':
                clear_screen()
                typing_effect("Thanks for exploring Python Concepts!", 0.01)
                print(Fore.LIGHTGREEN_EX + "\nGoodbye!\n")
                break
            case _:
                print(Fore.RED + "\nInvalid choice! Please enter a number between 1-38.")
                time.sleep(0.5)
        pause()

# -------------------------
# Program start
# -------------------------
if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\nExiting program (keyboard interrupt). Goodbye.")


