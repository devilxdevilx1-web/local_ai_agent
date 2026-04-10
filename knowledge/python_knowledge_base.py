"""
Complete Python Knowledge Base — A to Z
Each entry has: topic, category, difficulty, explanation, and runnable example code.
"""

PYTHON_KNOWLEDGE = [

    # ─── BASICS ───────────────────────────────────────────────
    {
        "id": "variables",
        "topic": "Variables and data types",
        "category": "basics",
        "difficulty": "beginner",
        "aliases": ["variable", "data type", "types", "int", "str", "float", "bool"],
        "explanation": """
Python has several built-in data types:
- int   → whole numbers: 42, -7, 0
- float → decimal numbers: 3.14, -0.5
- str   → text: "hello", 'world'
- bool  → True or False
- None  → absence of a value

Variables are created with a simple assignment — no type declaration needed.
Python figures out the type automatically (this is called dynamic typing).
        """,
        "code": """
# Integers
age = 25
year = 2024

# Floats
price = 19.99
pi = 3.14159

# Strings
name = "Alice"
greeting = 'Hello, World!'

# Boolean
is_active = True
is_deleted = False

# None
result = None

# Check the type of anything
print(type(age))       # <class 'int'>
print(type(price))     # <class 'float'>
print(type(name))      # <class 'str'>
print(type(is_active)) # <class 'bool'>

# Multiple assignment
x = y = z = 0
a, b, c = 1, 2, 3
print(a, b, c)  # 1 2 3
        """
    },



    {
        "id": "strings",
        "topic": "Strings and string methods",
        "category": "basics",
        "difficulty": "beginner",
        "aliases": ["string", "text", "str", "f-string", "format", "slice"],
        "explanation": """
Strings are sequences of characters. Python has powerful built-in string methods
and modern f-strings for easy formatting.
        """,
        "code": """
name = "Python Programming"

# Basic operations
print(len(name))           # 18 — length
print(name.upper())        # PYTHON PROGRAMMING
print(name.lower())        # python programming
print(name.replace("Python", "Java"))  # Java Programming

# Slicing: [start:end:step]
print(name[0:6])   # Python
print(name[-11:])  # Programming
print(name[::2])   # every 2nd character

# f-strings (best way to insert variables into strings)
language = "Python"
version = 3.11
print(f"I am learning {language} {version}")

# Useful methods
sentence = "  hello world  "
print(sentence.strip())          # remove whitespace
print(sentence.strip().title())  # Hello World
print("hello,world".split(","))  # ['hello', 'world']
print("-".join(["a", "b", "c"])) # a-b-c

# Check contents
print("hello".startswith("hel"))  # True
print("hello".endswith("lo"))     # True
print("ell" in "hello")           # True
        """
    },

    {
        "id": "lists",
        "topic": "Lists",
        "category": "basics",
        "difficulty": "beginner",
        "aliases": ["list", "array", "append", "pop", "sort", "index"],
        "explanation": """
Lists are ordered, mutable (changeable) collections. They can hold any mix of types.
Lists are one of the most-used data structures in Python.
        """,
        "code": """
# Creating lists
fruits = ["apple", "banana", "cherry"]
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
mixed = [1, "hello", True, 3.14]

# Access by index (0-based)
print(fruits[0])   # apple
print(fruits[-1])  # cherry (last item)

# Slicing
print(numbers[2:5])  # [4, 1, 5]

# Modify
fruits.append("date")         # add to end
fruits.insert(1, "avocado")   # insert at position
fruits.remove("banana")       # remove by value
popped = fruits.pop()         # remove and return last item
fruits[0] = "apricot"         # change item

# Useful operations
print(len(fruits))            # length
print(sorted(numbers))        # sorted copy
print(numbers.count(1))       # count occurrences
print(numbers.index(9))       # find position

# List comprehension — the Pythonic way to build lists
squares = [x**2 for x in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]

evens = [x for x in range(20) if x % 2 == 0]
print(evens)    # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]
        """
    },

    {
        "id": "dictionaries",
        "topic": "Dictionaries",
        "category": "basics",
        "difficulty": "beginner",
        "aliases": ["dict", "dictionary", "key", "value", "hashmap", "map"],
        "explanation": """
Dictionaries store key-value pairs. Think of them like a real dictionary:
you look up a word (key) to get its definition (value).
Keys must be unique and immutable (strings, numbers, tuples).
        """,
        "code": """
# Create
person = {
    "name": "Alice",
    "age": 30,
    "city": "Mumbai"
}

# Access
print(person["name"])              # Alice
print(person.get("age"))           # 30
print(person.get("salary", 0))     # 0 — default if key missing

# Modify
person["age"] = 31                 # update
person["email"] = "a@example.com"  # add new key
del person["city"]                 # delete

# Loop through
for key in person:
    print(key, "->", person[key])

for key, value in person.items():
    print(f"{key}: {value}")

# Useful methods
print(person.keys())    # all keys
print(person.values())  # all values

# Dict comprehension
squares = {x: x**2 for x in range(1, 6)}
print(squares)  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# Nested dict
company = {
    "name": "TechCorp",
    "address": {"city": "Bangalore", "pin": "560001"}
}
print(company["address"]["city"])  # Bangalore
        """
    },

    {
        "id": "tuples_sets",
        "topic": "Tuples and sets",
        "category": "basics",
        "difficulty": "beginner",
        "aliases": ["tuple", "set", "immutable", "frozenset", "union", "intersection"],
        "explanation": """
Tuple: ordered, IMMUTABLE collection. Use when data should not change (coordinates, RGB values).
Set: unordered collection of UNIQUE items. Great for deduplication and membership tests.
        """,
        "code": """
# TUPLES — immutable lists
point = (3, 7)
rgb = (255, 128, 0)
x, y = point          # unpacking
print(x, y)           # 3 7

# Tuples are faster than lists and protect data from changes
# point[0] = 99  # ← this would raise TypeError

# Single-element tuple needs a trailing comma
single = (42,)
print(type(single))   # <class 'tuple'>

# SETS — unique items only
fruits = {"apple", "banana", "cherry", "apple"}
print(fruits)  # {'apple', 'banana', 'cherry'} — duplicate removed

# Add / remove
fruits.add("date")
fruits.discard("banana")  # won't error if missing

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
print(a | b)   # union: {1,2,3,4,5,6}
print(a & b)   # intersection: {3,4}
print(a - b)   # difference: {1,2}
print(a ^ b)   # symmetric difference: {1,2,5,6}

# Check membership (sets are O(1) — very fast)
print(3 in a)  # True
        """
    },

    # ─── CONTROL FLOW ─────────────────────────────────────────
    {
        "id": "conditionals",
        "topic": "If / elif / else conditionals",
        "category": "control_flow",
        "difficulty": "beginner",
        "aliases": ["if", "else", "elif", "condition", "conditional", "ternary"],
        "explanation": """
Conditionals let your program make decisions. Python uses indentation (4 spaces)
instead of curly braces to define blocks.
        """,
        "code": """
score = 75

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")

# One-line ternary expression
status = "pass" if score >= 60 else "fail"
print(status)

# Combining conditions
age = 25
has_id = True

if age >= 18 and has_id:
    print("Entry allowed")

# Checking multiple values with 'in'
day = "Saturday"
if day in ("Saturday", "Sunday"):
    print("It's the weekend!")

# Truthy / falsy — these all count as False:
# False, None, 0, 0.0, "", [], {}, set()
name = ""
if not name:
    print("Name is empty")
        """
    },

    {
        "id": "loops",
        "topic": "For loops and while loops",
        "category": "control_flow",
        "difficulty": "beginner",
        "aliases": ["for", "while", "loop", "iterate", "break", "continue", "range"],
        "explanation": """
Loops repeat code. 'for' loops iterate over a sequence.
'while' loops run until a condition becomes False.
        """,
        "code": """
# FOR loop — iterate over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# FOR with range
for i in range(5):        # 0,1,2,3,4
    print(i, end=" ")
print()

for i in range(2, 10, 2): # 2,4,6,8
    print(i, end=" ")
print()

# enumerate — get index AND value
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")

# zip — loop over two lists together
names = ["Alice", "Bob", "Carol"]
scores = [95, 87, 92]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# WHILE loop
count = 0
while count < 5:
    print(count, end=" ")
    count += 1
print()

# break — exit the loop early
for n in range(10):
    if n == 5:
        break
    print(n, end=" ")
print()  # 0 1 2 3 4

# continue — skip this iteration
for n in range(10):
    if n % 2 == 0:
        continue
    print(n, end=" ")  # 1 3 5 7 9
print()
        """
    },

    # ─── FUNCTIONS ────────────────────────────────────────────
    {
        "id": "functions",
        "topic": "Functions",
        "category": "functions",
        "difficulty": "beginner",
        "aliases": ["function", "def", "return", "parameter", "argument", "default"],
        "explanation": """
Functions are reusable blocks of code. They take inputs (parameters),
do work, and return outputs. Good functions do ONE thing well.
""",
        "code": """
# Basic function
def greet(name):
    return f"Hello, {name}!"

print(greet("Alice"))  # Hello, Alice!

# Default parameters
def power(base, exponent=2):
    return base ** exponent

print(power(3))     # 9  (exponent defaults to 2)
print(power(3, 3))  # 27

# Multiple return values (actually returns a tuple)
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([3, 1, 4, 1, 5, 9])
print(low, high)  # 1 9

# *args — accept any number of positional arguments
def total(*numbers):
    return sum(numbers)

print(total(1, 2, 3, 4, 5))  # 15

# **kwargs — accept any number of keyword arguments
def describe(**info):
    for key, value in info.items():
        print(f"  {key}: {value}")

describe(name="Alice", age=30, city="Delhi")

# Type hints (Python 3.5+) — optional but great for clarity
def add(a: int, b: int) -> int:
    return a + b

# Docstrings — always document your functions
def celsius_to_fahrenheit(celsius: float) -> float:
    "Convert Celsius temperature to Fahrenheit."
    return (celsius * 9/5) + 32

print(celsius_to_fahrenheit(100))  # 212.0
        """
    },

    {
        "id": "lambda",
        "topic": "Lambda functions",
        "category": "functions",
        "difficulty": "intermediate",
        "aliases": ["lambda", "anonymous function", "arrow function"],
        "explanation": """
Lambdas are small one-line anonymous functions. They're useful when you need
a simple function for a short time — especially with map(), filter(), sorted().
        """,
        "code": """
# Regular function vs lambda
def square(x):
    return x ** 2

square_lambda = lambda x: x ** 2

print(square(5))        # 25
print(square_lambda(5)) # 25

# Most useful: as a key for sorting
people = [
    {"name": "Charlie", "age": 30},
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 35},
]

# Sort by age
sorted_people = sorted(people, key=lambda p: p["age"])
for p in sorted_people:
    print(p["name"], p["age"])

# Sort strings by length
words = ["banana", "apple", "kiwi", "strawberry"]
print(sorted(words, key=lambda w: len(w)))

# With map() — apply function to every item
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
print(squared)  # [1, 4, 9, 16, 25]

# With filter() — keep items where function returns True
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)  # [2, 4]
        """
    },

    {
        "id": "decorators",
        "topic": "Decorators",
        "category": "functions",
        "difficulty": "intermediate",
        "aliases": ["decorator", "@", "wrapper", "functools", "wraps"],
        "explanation": """
A decorator is a function that wraps another function to add behaviour
without changing the original code. The @ syntax is shorthand for this wrapping.
Used heavily in web frameworks (Flask, FastAPI) and testing.
        """,
        "code": """
import time
from functools import wraps

# The simplest decorator
def shout(func):
    @wraps(func)   # preserves the original function's name and docstring
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()
    return wrapper

@shout
def greet(name):
    return f"hello, {name}"

print(greet("alice"))  # HELLO, ALICE

# Practical: timing decorator
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))

slow_sum(1_000_000)

# Decorator with arguments
def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def say_hi():
    print("Hi!")

say_hi()  # prints "Hi!" 3 times

# Stacking decorators
@timer
@shout
def hello(name):
    return f"hello {name}"

hello("world")
        """
    },

    {
        "id": "generators",
        "topic": "Generators and yield",
        "category": "functions",
        "difficulty": "intermediate",
        "aliases": ["generator", "yield", "iterator", "lazy", "next"],
        "explanation": """
Generators produce values one at a time using 'yield'. They're memory-efficient
because they don't store all values at once. Perfect for large datasets or
infinite sequences.
        """,
        "code": """
# Regular function — builds the whole list in memory
def get_squares_list(n):
    return [x**2 for x in range(n)]

# Generator — produces one value at a time
def get_squares_gen(n):
    for x in range(n):
        yield x**2   # pause here, return x**2, resume on next call

# Usage is identical
for sq in get_squares_gen(5):
    print(sq, end=" ")  # 0 1 4 9 16
print()

# Generators are lazy — the values don't exist until asked for
gen = get_squares_gen(1_000_000)
print(next(gen))  # 0
print(next(gen))  # 1
print(next(gen))  # 4
# Only 3 numbers were ever computed

# Generator expression (like list comprehension but with parentheses)
squares = (x**2 for x in range(10))
print(sum(squares))  # 285

# Infinite generator
def count_up(start=0):
    n = start
    while True:
        yield n
        n += 1

counter = count_up(10)
for _ in range(5):
    print(next(counter), end=" ")  # 10 11 12 13 14
print()

# Practical: reading a huge file line by line
def read_large_file(filepath):
    with open(filepath) as f:
        for line in f:
            yield line.strip()

# This reads one line at a time — never loads the whole file into memory
        """
    },

    # ─── OOP ──────────────────────────────────────────────────
    {
        "id": "classes",
        "topic": "Classes and objects",
        "category": "oop",
        "difficulty": "intermediate",
        "aliases": ["class", "object", "oop", "__init__", "self", "instance", "attribute", "method"],
        "explanation": """
Classes are blueprints for creating objects. An object is an instance of a class.
OOP organises code around data (attributes) and behaviour (methods).
        """,
        "code": """
class BankAccount:
    # Class attribute — shared by all instances
    bank_name = "PyBank"

    # Constructor — called when you create an object
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner       # instance attribute
        self.balance = balance

    # Method — a function that belongs to the class
    def deposit(self, amount: float) -> None:
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount:.2f}. New balance: ₹{self.balance:.2f}")

    def withdraw(self, amount: float) -> bool:
        if amount > self.balance:
            print("Insufficient funds!")
            return False
        self.balance -= amount
        print(f"Withdrew ₹{amount:.2f}. New balance: ₹{self.balance:.2f}")
        return True

    # __str__ — what print() shows
    def __str__(self) -> str:
        return f"BankAccount({self.owner}, ₹{self.balance:.2f})"

    # __repr__ — unambiguous representation for debugging
    def __repr__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance={self.balance})"


# Create objects
acc1 = BankAccount("Alice", 1000.0)
acc2 = BankAccount("Bob")

acc1.deposit(500)
acc1.withdraw(200)
acc1.withdraw(2000)

print(acc1)  # BankAccount(Alice, ₹1300.00)
print(BankAccount.bank_name)  # PyBank
        """
    },

    {
        "id": "inheritance",
        "topic": "Inheritance and polymorphism",
        "category": "oop",
        "difficulty": "intermediate",
        "aliases": ["inheritance", "polymorphism", "super", "subclass", "parent", "child", "override"],
        "explanation": """
Inheritance lets a class reuse code from another class.
Polymorphism means different classes can share the same interface but behave differently.
        """,
        "code": """
class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        raise NotImplementedError("Subclasses must implement speak()")

    def __str__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name})"


class Dog(Animal):
    def speak(self) -> str:
        return f"{self.name} says: Woof!"

    def fetch(self) -> str:
        return f"{self.name} fetches the ball!"


class Cat(Animal):
    def speak(self) -> str:
        return f"{self.name} says: Meow!"


class Duck(Animal):
    def speak(self) -> str:
        return f"{self.name} says: Quack!"


# Polymorphism — same method call, different behaviour
animals = [Dog("Rex"), Cat("Whiskers"), Duck("Donald")]

for animal in animals:
    print(animal.speak())  # each behaves differently

# Inheritance + super()
class GuideDog(Dog):
    def __init__(self, name: str, owner: str):
        super().__init__(name)   # call parent __init__
        self.owner = owner

    def guide(self) -> str:
        return f"{self.name} guides {self.owner} safely."

guide = GuideDog("Buddy", "Alice")
print(guide.speak())    # inherited from Dog
print(guide.guide())    # own method
print(isinstance(guide, Dog))     # True
print(isinstance(guide, Animal))  # True
        """
    },

    {
        "id": "dunder_methods",
        "topic": "Dunder (magic) methods",
        "category": "oop",
        "difficulty": "advanced",
        "aliases": ["dunder", "magic method", "__len__", "__add__", "__eq__", "__lt__", "operator overloading"],
        "explanation": """
Dunder methods (double underscore) let your classes work with Python's built-in
operations like +, -, len(), print(), comparison operators, and more.
        """,
        "code": """
class Vector:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    # print(v) — human-readable
    def __str__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    # repr(v) — detailed for debugging
    def __repr__(self) -> str:
        return f"Vector(x={self.x}, y={self.y})"

    # v1 + v2
    def __add__(self, other: "Vector") -> "Vector":
        return Vector(self.x + other.x, self.y + other.y)

    # v1 - v2
    def __sub__(self, other: "Vector") -> "Vector":
        return Vector(self.x - other.x, self.y - other.y)

    # v * scalar
    def __mul__(self, scalar: float) -> "Vector":
        return Vector(self.x * scalar, self.y * scalar)

    # len(v) — magnitude
    def __len__(self) -> int:
        return int((self.x**2 + self.y**2) ** 0.5)

    # v1 == v2
    def __eq__(self, other: "Vector") -> bool:
        return self.x == other.x and self.y == other.y

    # v1 < v2 (compare by magnitude)
    def __lt__(self, other: "Vector") -> bool:
        return len(self) < len(other)


v1 = Vector(3, 4)
v2 = Vector(1, 2)

print(v1)           # Vector(3, 4)
print(v1 + v2)      # Vector(4, 6)
print(v1 - v2)      # Vector(2, 2)
print(v1 * 3)       # Vector(9, 12)
print(len(v1))      # 5 (magnitude: sqrt(9+16) = 5)
print(v1 == v2)     # False
print(v2 < v1)      # True

vectors = [Vector(5,5), Vector(1,1), Vector(3,4)]
print(sorted(vectors))  # sorted by magnitude
        """
    },

    # ─── ERROR HANDLING ───────────────────────────────────────
    {
        "id": "exceptions",
        "topic": "Exception handling",
        "category": "error_handling",
        "difficulty": "intermediate",
        "aliases": ["exception", "try", "except", "finally", "raise", "error", "valueerror", "typeerror"],
        "explanation": """
Exceptions handle errors gracefully instead of crashing your program.
Python has many built-in exceptions and you can create your own.
        """,
        "code": """
# Basic try/except
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
        return None
    else:
        # runs only if no exception occurred
        print(f"Success: {a} / {b} = {result}")
        return result
    finally:
        # ALWAYS runs, even if exception occurred
        print("--- divide() finished ---")

divide(10, 2)
divide(10, 0)

# Catching multiple exceptions
def parse_input(value):
    try:
        return int(value)
    except ValueError:
        print(f"'{value}' is not a valid integer")
    except TypeError:
        print("Expected a string or number")

parse_input("42")
parse_input("hello")
parse_input(None)

# Custom exceptions
class InsufficientFundsError(Exception):
    def __init__(self, amount, balance):
        super().__init__(f"Cannot withdraw ₹{amount}. Balance: ₹{balance}")
        self.amount = amount
        self.balance = balance

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(amount, balance)
    return balance - amount

try:
    new_balance = withdraw(100, 500)
except InsufficientFundsError as e:
    print(e)

# Catching all exceptions (use sparingly!)
try:
    x = int("bad") + 1/0
except Exception as e:
    print(f"Caught: {type(e).__name__}: {e}")
        """
    },

    # ─── MODULES & FILES ──────────────────────────────────────
    {
        "id": "file_io",
        "topic": "File I/O — reading and writing files",
        "category": "file_io",
        "difficulty": "intermediate",
        "aliases": ["file", "open", "read", "write", "with", "csv", "json", "io"],
        "explanation": """
Python makes file reading/writing easy. Always use 'with' statements —
they automatically close the file even if an error occurs.
        """,
        "code": """
import json

# WRITING a text file
with open("example.txt", "w") as f:
    f.write("Hello, World!\\n")
    f.write("Second line\\n")
    f.writelines(["Line 3\\n", "Line 4\\n"])

# READING a text file
with open("example.txt", "r") as f:
    content = f.read()    # entire file as string
    print(content)

with open("example.txt", "r") as f:
    lines = f.readlines()  # list of lines
    print(lines)

with open("example.txt", "r") as f:
    for line in f:         # memory-efficient line-by-line
        print(line.strip())

# APPENDING to a file
with open("example.txt", "a") as f:
    f.write("Appended line\\n")

# JSON files — save/load Python dicts
data = {
    "name": "Alice",
    "scores": [95, 87, 92],
    "active": True
}

# Write JSON
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

# Read JSON
with open("data.json", "r") as f:
    loaded = json.load(f)
    print(loaded["name"])    # Alice
    print(loaded["scores"])  # [95, 87, 92]

print("Files written and read successfully!")
        """
    },

    # ─── ADVANCED ─────────────────────────────────────────────
    {
        "id": "comprehensions",
        "topic": "Comprehensions — list, dict, set",
        "category": "advanced",
        "difficulty": "intermediate",
        "aliases": ["comprehension", "list comprehension", "dict comprehension", "set comprehension"],
        "explanation": """
Comprehensions are a Pythonic shorthand for creating lists, dicts, and sets.
They're usually faster and more readable than equivalent for loops.
        """,
        "code": """
# List comprehension
squares = [x**2 for x in range(1, 11)]
print(squares)

# With condition (filter)
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(even_squares)  # [4, 16, 36, 64, 100]

# Nested comprehension — flatten a 2D list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(flat)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# Dict comprehension
words = ["hello", "world", "python"]
lengths = {word: len(word) for word in words}
print(lengths)  # {'hello': 5, 'world': 5, 'python': 6}

# Invert a dictionary
original = {"a": 1, "b": 2, "c": 3}
inverted = {v: k for k, v in original.items()}
print(inverted)  # {1: 'a', 2: 'b', 3: 'c'}

# Set comprehension
sentence = "the quick brown fox jumps over the lazy dog"
unique_first_letters = {word[0] for word in sentence.split()}
print(sorted(unique_first_letters))

# Generator expression (memory-efficient)
total = sum(x**2 for x in range(1_000_000))
print(total)
        """
    },

    {
        "id": "closures",
        "topic": "Closures",
        "category": "advanced",
        "difficulty": "advanced",
        "aliases": ["closure", "enclosed", "nonlocal", "inner function", "factory"],
        "explanation": """
A closure is a function that remembers variables from its enclosing scope
even after that scope has finished executing. Closures are how decorators work internally.
        """,
        "code": """
# Simple closure
def make_multiplier(factor):
    def multiply(x):
        return x * factor   # 'factor' is captured from outer scope
    return multiply         # return the inner function itself

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))   # 10
print(triple(5))   # 15
print(double(10))  # 20

# The closure 'remembers' factor even after make_multiplier() has returned
print(double.__closure__[0].cell_contents)  # 2

# Counter using closure
def make_counter(start=0):
    count = start

    def increment(step=1):
        nonlocal count    # tell Python to use the outer 'count'
        count += step
        return count

    def reset():
        nonlocal count
        count = start

    def get():
        return count

    return increment, reset, get

inc, reset, get = make_counter(10)
print(inc())    # 11
print(inc())    # 12
print(inc(5))   # 17
print(get())    # 17
reset()
print(get())    # 10

# Closure as a simple cache (memoization)
def make_cached_adder(x):
    cache = {}
    def add(y):
        if y not in cache:
            cache[y] = x + y
        return cache[y]
    return add

add5 = make_cached_adder(5)
print(add5(3))   # 8
print(add5(10))  # 15
        """
    },

    {
        "id": "context_managers",
        "topic": "Context managers and the 'with' statement",
        "category": "advanced",
        "difficulty": "advanced",
        "aliases": ["context manager", "with", "__enter__", "__exit__", "contextlib"],
        "explanation": """
Context managers handle setup and teardown automatically. The 'with' statement
guarantees cleanup even if an exception occurs. Files, database connections,
and locks all commonly use context managers.
        """,
        "code": """
from contextlib import contextmanager
import time

# Class-based context manager
class Timer:
    def __enter__(self):
        self.start = time.time()
        print("Timer started")
        return self          # available as 'as' variable

    def __exit__(self, exc_type, exc_val, exc_tb):
        elapsed = time.time() - self.start
        print(f"Timer stopped: {elapsed:.4f}s")
        return False         # don't suppress exceptions

with Timer() as t:
    total = sum(range(1_000_000))
    print(f"Sum = {total}")

# Generator-based context manager (simpler to write)
@contextmanager
def managed_resource(name):
    print(f"Acquiring {name}")
    try:
        yield name.upper()   # value available as 'as' variable
    finally:
        print(f"Releasing {name}")  # always runs

with managed_resource("database connection") as res:
    print(f"Using: {res}")

# Multiple context managers
with managed_resource("resource A") as a, managed_resource("resource B") as b:
    print(f"Working with {a} and {b}")

# Custom context manager for temporary directory-like behaviour
@contextmanager
def temp_list():
    data = []
    print("List created")
    yield data
    data.clear()
    print(f"List cleared")

with temp_list() as lst:
    lst.extend([1, 2, 3])
    print(f"Inside: {lst}")
print("After 'with': list was cleared automatically")
        """
    },

    {
        "id": "iterators",
        "topic": "Iterators and the iterator protocol",
        "category": "advanced",
        "difficulty": "advanced",
        "aliases": ["iterator", "__iter__", "__next__", "StopIteration", "iterable"],
        "explanation": """
An iterator is any object that implements __iter__() and __next__().
This is the protocol that makes 'for' loops work. You can make your own.
        """,
        "code": """
# Custom iterator — countdown
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self   # the iterator IS the object

    def __next__(self):
        if self.current <= 0:
            raise StopIteration   # signal that iteration is done
        value = self.current
        self.current -= 1
        return value

for n in Countdown(5):
    print(n, end=" ")  # 5 4 3 2 1
print()

# Converting to list (works because it's iterable)
print(list(Countdown(5)))  # [5, 4, 3, 2, 1]

# Infinite iterator — Fibonacci numbers
class Fibonacci:
    def __init__(self):
        self.a, self.b = 0, 1

    def __iter__(self):
        return self

    def __next__(self):
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        return value

fib = Fibonacci()
first_10 = [next(fib) for _ in range(10)]
print(first_10)  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

# itertools — powerful built-in iteration tools
import itertools

# islice — take first N from an infinite iterator
fib2 = Fibonacci()
print(list(itertools.islice(fib2, 10)))

# chain — combine multiple iterables
combined = list(itertools.chain([1,2,3], [4,5,6], [7,8,9]))
print(combined)

# product — cartesian product
suits = ['H', 'D']
ranks = ['A', 'K', 'Q']
cards = list(itertools.product(ranks, suits))
print(cards)
        """
    },

    {
        "id": "type_hints",
        "topic": "Type hints and annotations",
        "category": "advanced",
        "difficulty": "intermediate",
        "aliases": ["type hint", "typing", "annotation", "Optional", "Union", "List", "Dict"],
        "explanation": """
Type hints tell readers (and tools like mypy) what types your functions expect.
They're optional at runtime but invaluable for larger codebases.
        """,
        "code": """
from typing import Optional, Union, Callable
from collections.abc import Sequence

# Basic type hints
def greet(name: str) -> str:
    return f"Hello, {name}"

def add(a: int, b: int) -> int:
    return a + b

# Optional — value can be that type or None
def find_user(user_id: int) -> Optional[str]:
    users = {1: "Alice", 2: "Bob"}
    return users.get(user_id)   # returns str or None

print(find_user(1))   # Alice
print(find_user(99))  # None

# Union — can be one of several types
def process(value: Union[int, str]) -> str:
    return str(value).upper()

# Python 3.10+ shorthand for Union
def process_new(value: int | str) -> str:
    return str(value).upper()

# Collection types
def sum_numbers(numbers: list[int]) -> int:
    return sum(numbers)

def get_config() -> dict[str, int]:
    return {"timeout": 30, "retries": 3}

# Callable — for function types
def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)

print(apply(lambda x: x**2, 5))  # 25

# TypeAlias — name complex types
Matrix = list[list[float]]

def transpose(matrix: Matrix) -> Matrix:
    return [list(row) for row in zip(*matrix)]

m: Matrix = [[1, 2, 3], [4, 5, 6]]
print(transpose(m))  # [[1, 4], [2, 5], [3, 6]]
        """
    },

    {
        "id": "dataclasses",
        "topic": "Dataclasses",
        "category": "advanced",
        "difficulty": "intermediate",
        "aliases": ["dataclass", "@dataclass", "field", "frozen", "post_init"],
        "explanation": """
Dataclasses automatically generate __init__, __repr__, __eq__ and more.
They're perfect for classes that mainly store data, reducing boilerplate significantly.
        """,
        "code": """
from dataclasses import dataclass, field
from typing import ClassVar

@dataclass
class Point:
    x: float
    y: float

    def distance_to_origin(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5

p1 = Point(3.0, 4.0)
p2 = Point(3.0, 4.0)

print(p1)              # Point(x=3.0, y=4.0)  ← __repr__ auto-generated
print(p1 == p2)        # True  ← __eq__ auto-generated
print(p1.distance_to_origin())  # 5.0

# With defaults
@dataclass
class Student:
    name: str
    age: int
    grades: list = field(default_factory=list)  # mutable default
    school: str = "Unknown"

    def average(self) -> float:
        return sum(self.grades) / len(self.grades) if self.grades else 0.0

s = Student("Alice", 20, [90, 85, 92])
print(s)
print(s.average())  # 89.0

# Frozen dataclass — immutable (like a named tuple with methods)
@dataclass(frozen=True)
class Color:
    r: int
    g: int
    b: int

    def as_hex(self) -> str:
        return f"#{self.r:02X}{self.g:02X}{self.b:02X}"

red = Color(255, 0, 0)
print(red.as_hex())  # #FF0000
# red.r = 128  ← FrozenInstanceError

# Dataclasses work with sorted/hashing when frozen
colors = [Color(0,255,0), Color(255,0,0), Color(0,0,255)]
print(sorted(colors))
        """
    },

    {
        "id": "async",
        "topic": "Async / await and asyncio",
        "category": "advanced",
        "difficulty": "advanced",
        "aliases": ["async", "await", "asyncio", "coroutine", "event loop", "concurrent"],
        "explanation": """
Async programming lets your code do other work while waiting for slow operations
(network requests, file I/O). It's NOT parallel threads — it's cooperative multitasking
on a single thread.
        """,
        "code": """
import asyncio
import time

# A coroutine — defined with async def
async def fetch_data(source: str, delay: float) -> str:
    print(f"  Starting fetch from {source}...")
    await asyncio.sleep(delay)   # simulates a slow network call
    print(f"  Done fetching from {source}")
    return f"Data from {source}"

# Running coroutines SEQUENTIALLY (slow)
async def sequential():
    start = time.time()
    r1 = await fetch_data("API 1", 1.0)
    r2 = await fetch_data("API 2", 1.0)
    print(f"Sequential: {time.time()-start:.1f}s")
    return [r1, r2]

# Running coroutines CONCURRENTLY (fast!)
async def concurrent():
    start = time.time()
    results = await asyncio.gather(
        fetch_data("API 1", 1.0),
        fetch_data("API 2", 1.0),
        fetch_data("API 3", 1.0),
    )
    print(f"Concurrent: {time.time()-start:.1f}s")
    return results

print("=== Sequential ===")
asyncio.run(sequential())   # takes ~2 seconds

print("\\n=== Concurrent ===")
asyncio.run(concurrent())   # takes ~1 second (all run at same time!)

# Async context manager
async def main():
    async with asyncio.timeout(5.0):
        result = await fetch_data("safe API", 0.5)
        print(result)

asyncio.run(main())
        """
    },

    {
        "id": "functools",
        "topic": "functools — higher-order functions",
        "category": "advanced",
        "difficulty": "advanced",
        "aliases": ["functools", "lru_cache", "partial", "reduce", "cache", "memoize"],
        "explanation": """
functools provides tools for working with functions as objects.
lru_cache is one of the most practically useful — it adds memoization with one line.
        """,
        "code": """
from functools import lru_cache, partial, reduce, wraps
import time

# lru_cache — automatic memoization
@lru_cache(maxsize=128)
def fibonacci(n: int) -> int:
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

start = time.time()
print(fibonacci(35))   # 9227465 — computed in milliseconds!
print(f"Time: {time.time()-start:.4f}s")

# Cache info
print(fibonacci.cache_info())

# partial — fix some arguments of a function
def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube   = partial(power, exponent=3)

print(square(5))  # 25
print(cube(3))    # 27
print(list(map(square, [1,2,3,4,5])))  # [1, 4, 9, 16, 25]

# reduce — apply a function cumulatively
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda a, b: a * b, numbers)
print(product)  # 120  (1*2*3*4*5)

# Running total
running_max = reduce(lambda a, b: a if a > b else b, [3,1,4,1,5,9,2,6])
print(running_max)  # 9
        """
    },

    # ─── DESIGN PATTERNS ──────────────────────────────────────
    {
        "id": "design_patterns",
        "topic": "Common design patterns in Python",
        "category": "patterns",
        "difficulty": "advanced",
        "aliases": ["design pattern", "singleton", "factory", "observer", "strategy", "pattern"],
        "explanation": """
Design patterns are proven solutions to recurring problems.
Here are the 4 most common ones in Python, each in minimal code.
        """,
        "code": """
# 1. SINGLETON — only one instance ever exists
class DatabaseConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.connected = False
        return cls._instance

    def connect(self):
        self.connected = True
        print(f"Connected (id={id(self)})")

db1 = DatabaseConnection()
db2 = DatabaseConnection()
db1.connect()
print(db1 is db2)        # True — same object!
print(db2.connected)     # True

# 2. FACTORY — create objects without specifying class
class Shape:
    def area(self): raise NotImplementedError

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14159 * self.r**2

class Rectangle(Shape):
    def __init__(self, w, h): self.w, self.h = w, h
    def area(self): return self.w * self.h

# 3. OBSERVER — notify subscribers when state changes
class Subject:
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        self._observers.append(observer)

    def notify(self):
        for observer in self._observers:
            observer.update(self)

class Observer:
    def update(self, subject):
        print(f"Observer notified: {subject.state}")

subject = Subject()
obs1 = Observer()
obs2 = Observer()
subject.attach(obs1)
subject.attach(obs2)
subject.state = "new data"
subject.notify()

# 4. STRATEGY — swap algorithms at runtime
class Sorter:
    def __init__(self, strategy):
        self.strategy = strategy

    def sort(self, data):
        return self.strategy(data)

def bubble_sort(data):
    # Simple bubble sort implementation
    n = len(data)
    for i in range(n):
        for j in range(0, n-i-1):
            if data[j] > data[j+1]:
                data[j], data[j+1] = data[j+1], data[j]
    return data

def quick_sort(data):
    if len(data) <= 1:
        return data
    pivot = data[len(data) // 2]
    left = [x for x in data if x < pivot]
    middle = [x for x in data if x == pivot]
    right = [x for x in data if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

sorter = Sorter(bubble_sort)
print(sorter.sort([3, 1, 4, 1, 5]))
sorter.strategy = quick_sort
print(sorter.sort([3, 1, 4, 1, 5]))
        """
    }
]

# Create a lookup dictionary for fast access by ID
KNOWLEDGE_BY_ID = {entry["id"]: entry for entry in PYTHON_KNOWLEDGE}

# Categories for filtering topics
CATEGORIES = {
    "basics": [
        "variables",
        "data types",
        "input/output",
        "operators"
    ],
    "control_flow": [
        "if statements",
        "loops",
        "break",
        "continue"
    ],
    "functions": [
        "def functions",
        "arguments",
        "return values",
        "lambda"
    ],
    "data_structures": [
        "lists",
        "tuples",
        "sets",
        "dictionaries"
    ],
    "advanced": [
        "decorators",
        "generators",
        "context managers",
        "OOP"
    ]
}
