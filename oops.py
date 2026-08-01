# OOP (Object Oriented Programming)

# Class is a blueprint.
# Object is an instance of a class.

class Car:

    # Constructor (__init__) is automatically called when an object is created.
    def __init__(self, brand, year):
        self.brand = brand      # self refers to the current object
        self.year = year

    def display(self):
        print(f"Brand: {self.brand}, Year: {self.year}")


# Creating Objects
car1 = Car("BMW", 2024)
car2 = Car("Audi", 2023)

car1.display()
car2.display()

####################################################

# self refers to the current object.

class Student:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}")

student = Student("John")
student.introduce()

###################################################

# Child class inherits properties and methods from Parent class.

class Animal:

    def speak(self):
        print("Animal makes a sound")


class Dog(Animal):
    pass

dog = Dog()
dog.speak()


####################################################

# Child class provides its own implementation.

class Animal:

    def speak(self):
        print("Animal sound")


class Dog(Animal):

    def speak(self):
        print("Bark")


class Cat(Animal):

    def speak(self):
        print("Meow")


dog = Dog()
cat = Cat()

dog.speak()
cat.speak()

###################################

# all() returns True if ALL elements are True.

numbers = [True, True, True]
print(all(numbers))      # True

numbers = [True, False, True]
print(all(numbers))      # False

nums = [2,4,6,8]

print(all(x % 2 == 0 for x in nums))     # True



#Counter
from collections import Counter

text = "banana"

counter = Counter(text)

print(counter)
# Counter({'a':3,'n':2,'b':1})

print(counter['a'])      # 3

print(counter.most_common(1))
# [('a',3)]

#defaultdict

from collections import defaultdict

student_marks = defaultdict(int)

student_marks["John"] += 10
student_marks["John"] += 5

print(student_marks["John"])     # 15

print(student_marks["Alice"])    # 0 (No KeyError)

#deque

from collections import deque

queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

print(queue)

queue.popleft()

print(queue)

queue.appendleft(5)

print(queue)

#heapq

import heapq

numbers = [5,2,8,1,9]

heapq.heapify(numbers)

print(numbers)

print(heapq.heappop(numbers))      # Smallest element

heapq.heappush(numbers,3)

print(numbers)

#itertools

from itertools import product, permutations, combinations

print(list(product([1,2],[3,4])))

print(list(permutations([1,2,3],2)))

print(list(combinations([1,2,3],2)))


#
# Mutable objects can change after creation.
# Immutable objects cannot.

# Mutable
my_list = [1,2,3]
my_list.append(4)

print(my_list)

# Immutable
my_string = "Python"

# Creates a new string
my_string = my_string + " Programming"

print(my_string)

# == compares values.
# is compares memory locations (identity).

a = [1,2,3]
b = [1,2,3]
c = a

print(a == b)      # True

print(a is b)      # False

print(a is c)      # True

#Shallow and Deep Copy
import copy

original = [[1,2],[3,4]]

# Shallow Copy
shallow = copy.copy(original)

# Deep Copy
deep = copy.deepcopy(original)

original[0][0] = 100

print(original)
print(shallow)
print(deep)

'''

Class        -> Blueprint

Object       -> Instance of a class

Constructor  -> __init__()

self         -> Current object

Inheritance  -> Reuse parent class

Overriding   -> Child replaces parent method

all()        -> True if every element is True

Counter      -> Count frequencies

defaultdict  -> Dictionary with default values

deque        -> Fast queue/stack

heapq        -> Priority Queue (Min Heap)

itertools    -> Efficient iteration utilities

Mutable      -> Can change

Immutable    -> Cannot change

==           -> Compare values

is           -> Compare memory identity

copy.copy()      -> Shallow copy

copy.deepcopy()  -> Deep copy

'''

#Access 