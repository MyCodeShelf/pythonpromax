print("Hello World")
#age = input("Enter age: ")
#print(f"Your age is {age}") #f
print(input("Enter your name: ")) # this will print the name entered by the user
is_adult = True
print(is_adult)
#Age Calculator
"""
birth_year = input("Enter your birth year: ")
found_age = 2026 - int(birth_year) #typecasting birth_year to int because input() returns a string
print("Your age is " + str(found_age))
"""
#sum calculator
'''
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
total = int(num1) + float(num2) #
print("The sum of " + num1 + " and " + num2 + " is " + str(total)) #typecasting sum to string because we cannot concatenate string and int/float
'''
#String operations
name = "python programming first phase"
print(name.capitalize()) #returns the string with the first character capitalized
print(name.upper()) #returns the string in uppercase
print(name.lower()) #returns the string in lowercase
print(name.title()) #returns the string with the first character of each word capitalized
print(name.strip('p')) #returns the string with the specified characters removed from the beginning and end
print(name.replace("first", "second")) #returns the string with the specified substring replaced
print(name.split(" ")) #returns a list of words in the string
print(name.find("first")) #returns the index of the first occurrence of the substring
print(name.count("first")) #returns the number of occurrences of the substring
print(name.startswith("python")) #returns True if the string starts with the substring
print(name.endswith("phase")) #returns True if the string ends with the substring
print(name.isalpha()) #returns True if all characters in the string are alphabetic
print(name.isdigit()) #returns True if all characters in the string are digits
print(name.isalnum()) #returns True if all characters in the string are alphanumeric that is, alphabetic and numeric
print(name.islower()) #returns True if all characters in the string are lowercase
print(name.isupper()) #returns True if all characters in the string are uppercase
print(name.isspace()) #returns True if all characters in the string are whitespace
print(name.swapcase()) #returns a string with the case of the characters swapped
print(len(name)) #returns the length of the string
print(name.index("first")) #returns the index of the first occurrence of the substring
print(name.rindex("first")) #returns the index of the last occurrence of the substring
print(name.rfind("first")) #returns the index of the last occurrence of the substring
print(name.partition("first")) #returns a tuple containing the part before the substring, the substring, and the part after the substring
print(name.rpartition("first")) #returns a tuple containing the part before the substring, the substring, and the part after the substring
print(name.center(50, "-")) #returns a string centered in a field of the specified width
print(name.ljust(50, "-")) #returns a string left-justified in a field of the specified width
print(name.rjust(50, "-")) #returns a string right-justified in a field of the specified width
print(name.zfill(50)) #returns a string left-padded with zeros to the specified width
print(name.isprintable()) #returns True if all characters in the string are printable meaning that they can be displayed on the screen

#Functions with default parameters
def greet(message = "Hello"):
    print(message)

greet("Good Day")

#Arithmetic operations
num1 = 10 
num1 += 5 # num1 = num1 + 5
num1 -= 3 # num1 = num1 - 3
num1 *= 2 # num1 = num1 * 2
num1 /= 4 # num1 = num1 / 4 
num1 %= 3 # num1 = num1 % 3
num1 **= 2 # num1 = num1 ** 2 (exponentiation i.e. num1 raised to the power of 2)
print(num1)

#Comparison operators
num1 = 10
print(num1 == 10) # True
print(num1 != 10) # False
print(num1 > 5) # True
print(num1 < 5) # False
print(num1 >= 5) # True
print(num1 <= 5) # False
x = 3 == 2 # False and x will be assigned the value of the expression 3 == 2 which is False
print(x) # False

#Logical operators
price = 100
print(price > 50 and price < 150) # True
print(price > 50 or price < 150) # True
print(not (price > 150)) # True , inverts the boolean value of the expression

#if else statements
age = 18
if age >= 18:
    print("You are an adult.")
    print("You are eligible to vote.")
elif age < 18:
    print("You are not an adult.")
    print("You are not eligible to vote.")
else:
    print("Invalid age.")
    print("You are not eligible to vote.")

#Loops
#while loop
count = 0
while count < 5:
    print(count)
    count += 1 # count = count + 1

#for loop
for i in range(5):
    print(i)

#Nested loops
for i in range(3):
    for j in range(3):
        print(i, j)

#do while loop is not available in python but we can simulate it using while loop
count = 0
while True:
    num = int(input("Enter a number: "))
    if num > 0:
        break

#multiplying int and string
num = 5
string = "Hello"
result = string * num #it will repeat the string 5 times
print(result) # HelloHelloHelloHelloHello

#List in python
my_list = [1, 2, 3, 4, 5]
print(my_list) # [1, 2, 3, 4, 5]
print(my_list[0]) # 1
print(my_list[-1]) # 5
my_list.append(6) # adds 6 to the end of the list
print(my_list) # [1, 2, 3, 4, 5, 6]
my_list.insert(0, 0) # adds 0 to the beginning of the list
print(my_list) # [0, 1, 2, 3, 4, 5, 6]
my_list.remove(3) # removes 3 from the list
print(my_list) # [0, 1, 2, 4, 5, 6]
my_list.pop() # removes the last element from the list
print(my_list) # [0, 1, 2, 4, 5]
my_list.pop(0) # removes the first element from the list
print(my_list) # [1, 2, 4, 5]
my_list[0] = 10 # changes the first element to 10
print(my_list) # [10, 2, 4, 5]
print(len(my_list)) # 4
print(my_list[0:2]) # [10, 2] returns a sublist from index 0 to 2 (not including 2)
my_list.clear() # removes all elements from the list
print(my_list) # []
print(1 in my_list) # False checks if 1 is in the list

#Tuples in python are immutable lists

my_tuple = (1, 2, 3, 4, 5)
print(my_tuple) # (1, 2, 3, 4, 5)
print(my_tuple[0]) # 1
print(my_tuple[-1]) # 5
print(len(my_tuple)) # 5
print(my_tuple[0:2]) # (1, 2) returns a subtuple from index 0 to 2 (not including 2)
print(1 in my_tuple) # True checks if 1 is in the tuple
print(my_tuple.count(1)) # 1 returns the number of occurrences of 1 in the tuple
print(my_tuple.index(1)) # 0 returns the index of the first occurrence of 1 in the tuple
print(my_tuple + (6, 7, 8)) # (1, 2, 3, 4, 5, 6, 7, 8) concatenates two tuples
print(my_tuple * 2) # (1, 2, 3, 4, 5, 1, 2, 3, 4, 5) repeats the tuple twice
print(my_tuple[::-1]) # (5, 4, 3, 2, 1) reverses the tuple
print(my_tuple[::2]) # (1, 3, 5) returns every second element of the tuple
print(my_tuple[1::2]) # (2, 4) returns every second element of the tuple starting from index 1
print(my_tuple[1:4]) # (2, 3, 4) returns a subtuple from index 1 to 4 (not including 4)

#dictionary in python are unordered collections of key-value pairs. They are mutable and can be changed after creation.
my_dict = {"name": "John", "age": 30, "city": "New York"}
print(my_dict) # {'name': 'John', 'age': 30, 'city': 'New York'}
print(my_dict["name"]) # John
print(my_dict.get("age")) # 30
print(my_dict.keys()) # dict_keys(['name', 'age', 'city']) returns a view object that displays a list of all the keys in the dictionary
print(my_dict.values()) #dict_values(['John', 30, 'New York']) returns a view object that displays a list of all the values in the dictionary
print(my_dict.items()) # dict_items([('name', 'John'), ('age', 30), ('city', 'New York')]) returns a view object that displays a list of all the key-value pairs in the dictionary
my_dict["age"] = 31 # changes the value of the key "age" to 31
print(my_dict) # {'name': 'John', 'age': 31, 'city': 'New York'}
my_dict["country"] = "USA" # adds a new key-value pair to the dictionary
print(my_dict) # {'name': 'John', 'age': 31, 'city': 'New York', 'country': 'USA'}
my_dict.pop("city") # removes the key-value pair with the key "city"
print(my_dict) # {'name': 'John', 'age': 31, 'country': 'USA'}
my_dict.clear() # removes all key-value pairs from the dictionary
print(my_dict) # {}

#Set in python are unordered collections of unique elements. They are mutable and can be changed after creation.
my_set = {1, 2, 3, 4, 5}
print(my_set) # {1, 2, 3, 4, 5}
print(len(my_set)) # 5
my_set.add(6) # adds 6 to the set
print(my_set) # {1, 2, 3, 4, 5, 6}
my_set.remove(3) # removes 3 from the set
print(my_set) # {1, 2, 4, 5, 6}
my_set.discard(4) # removes 4 from the set if it exists
print(my_set) # {1, 2, 5, 6}
print(1 in my_set) # True checks if 1 is in the set
print(7 in my_set) # False checks if 7 is in the set
print(my_set.union({7, 8, 9})) # {1, 2, 5, 6, 7, 8, 9} returns a new set with all elements from both sets
print(my_set.intersection({5, 6, 7})) # {5, 6} returns a new set with only the elements that are common to both sets
print(my_set.difference({5, 6, 7})) # {1, 2} returns a new set with only the elements that are in the first set but not in the second set
print(my_set.symmetric_difference({5, 6, 7})) # {1, 2, 7} returns a new set with only the elements that are in either set but not in both sets 
print(my_set.issubset({1, 2, 5, 6})) # True checks if the first set is a subset of the second set
print(my_set.issuperset({1, 2})) # True checks if the first set is a superset of the second set
print(my_set.isdisjoint({7, 8, 9})) # True checks if the first set has no elements in common with the second set
print(my_set.copy()) # {1, 2, 5, 6} returns a shallow copy of the set
print(my_set.clear()) # removes all elements from the set and returns None
print(my_set) # set() returns an empty set

#string in python are immutable sequences of characters. They are used to store and manipulate text.
my_string = "Hello World"
print(my_string) # Hello World
print(len(my_string)) # 11 returns the length of the string
print(my_string[0]) # H returns the first character of the string
print(my_string[-1]) # d returns the last character of the string
print(my_string[0:5]) # Hello returns a substring from index 0 to 5 (not including 5)
print(my_string[6:]) # World returns a substring from index 6 to the end of the string
print(my_string[:5]) # Hello returns a substring from the beginning of the string to index 5 (not including 5)
print(my_string[::2]) # HloWrd returns every second character of the string
print(my_string[::-1]) # dlroW olleH returns the string in reverse order
print(my_string.upper()) # HELLO WORLD returns the string in uppercase
print(my_string.lower()) # hello world returns the string in lowercase
print(my_string.capitalize()) # Hello world returns the string with the first character capitalized
print(my_string.title()) # Hello World returns the string with the first character of each word capitalized
print(my_string.strip()) # Hello World returns the string with leading and trailing whitespace removed
print(my_string.replace("World", "Python")) # Hello Python returns the string with the specified substring replaced
print(my_string.split(" ")) # ['Hello', 'World'] returns a list of words in the string
print(my_string.find("World")) # 6 returns the index of the first occurrence of the specified substring
print(my_string.count("o")) # 2 returns the number of occurrences of the specified substring
print(my_string.startswith("Hello")) # True checks if the string starts with the specified substring
print(my_string.endswith("World")) # True checks if the string ends with the specified substring
print(my_string.isalpha()) # False checks if all characters in the string are alphabetic
print(my_string.isdigit()) # False checks if all characters in the string are digits
print(my_string.isalnum()) # False checks if all characters in the string are alphanumeric
print(my_string.islower()) # False checks if all characters in the string are lowercase
print(my_string.isupper()) # False checks if all characters in the string are uppercase
print(my_string.isspace()) # False checks if all characters in the string are whitespace
print(my_string.swapcase()) # hELLO wORLD returns the string with the case of each character swapped
print(my_string.center(20, "-")) # ----Hello World----- returns the string centered in a field of the specified width
print(my_string.ljust(20, "-")) # Hello World--------- returns the string left-justified in a field of the specified width
print(my_string.rjust(20, "-")) # ---------Hello World returns the string right-justified in a field of the specified width
print(my_string.zfill(20)) # 0000000000Hello World returns the string left-padded with zeros to the specified width
print(my_string.isprintable()) # True checks if all characters in the string are printable
print(my_string.encode()) # b'Hello World' returns the string encoded as bytes
print(my_string.format()) # Hello World returns the string formatted using the specified format string
print(my_string.format_map({"name": "John"})) # Hello World returns the string formatted using the specified mapping

#switch case is not available in python but we can simulate it using if else statements
def switch_case(case):
    if case == 1:
        return "Case 1"
    elif case == 2:
        return "Case 2"
    elif case == 3:
        return "Case 3"
    else:
        return "Default case"
#also from python 3.10 we can use match case statements
'''
def match_case(case):
    match case:
        case 1:
            return "Case 1"
        case 2:
            return "Case 2"
        case 3:
            return "Case 3"
        case _:
            return "Default case"   
'''

#Walrus operator is available from python 3.8 and it allows us to assign a value to a variable as part of an expression
#example
if (n := len(my_string)) > 10:
    print(f"The length of the string is {n} which is greater than 10") #here f-string is used to format the string and {n} is replaced with the value of n

#arrays in python are available through the array module and they are used to store multiple values of the same type in a single variable
import array as arr
my_array = arr.array('i', [1, 2, 3, 4, 5]) # 'i' indicates that the array will hold integers
print(my_array)

#slices in python are used to access a range of elements in a sequence type like list, tuple, string etc.
my_list = [1, 2, 3, 4, 5]
print(my_list[1:4]) # [2, 3, 4] returns a sublist from index 1 to 4 (not including 4)
print(my_list[:3]) # [1, 2, 3] returns a sublist from the beginning of the list to index 3 (not including 3)
print(my_list[2:]) # [3, 4, 5] returns a sublist from index 2 to the end of the list
print(my_list[::2]) # [1, 3, 5] returns every second element of the list
print(my_list[::-1]) # [5, 4, 3, 2, 1] returns the list in reverse order

#Enumerate in python is a built-in function that allows us to iterate over a sequence and get the index and value of each element in the sequence
my_list = ['a', 'b', 'c', 'd', 'e']
for index, value in enumerate(my_list):
    print(f"Index: {index}, Value: {value}") #here f-string is used to format the string and {index} and {value} are replaced with the values of index and value respectively

#Zip in python is a built-in function that allows us to iterate over multiple sequences in parallel and get the corresponding elements from each sequence
list1 = [1, 2, 3, 4, 5]
list2 = ['a', 'b', 'c', 'd', 'e']
for num, char in zip(list1, list2):
    print(f"Number: {num}, Character: {char}") #here f-string is used to format the string and {num} and {char} are replaced with the values of num and char respectively

#list comprehension in python is a concise way to create lists using a single line of code
squared_list = [x**2 for x in range(10)] # creates a list of squares of numbers from 0 to 9
print(squared_list) # [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
even_list = [x for x in range(10) if x % 2 == 0] # creates a list of even numbers from 0 to 9
print(even_list) # [0, 2, 4, 6, 8]

#lambda functions in python are anonymous functions that can have any number of arguments but only one expression. They are used to create small, throwaway functions without having to give them a name.
#example
add = lambda x, y: x + y # creates a lambda function that adds two numbers
print(add(5, 3)) # 8 

factorial = lambda n: 1 if n == 0 else n * factorial(n - 1) # creates a recursive lambda function that calculates the factorial of a number
print(factorial(5)) # 120 

#Exceptions in python are errors that occur during the execution of a program. They can be handled using try and except blocks.
try:
    num = int(input("Enter a number: "))
    print(f"You entered {num}")
except ValueError:
    print("Invalid input. Please enter a valid number.")


#File handling in python is done using the built-in open() function. It allows us to read from and write to files.
#example
try:
    with open("test.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found. Please check the file path and try again.")

#Range in python is a built-in function that generates a sequence of numbers. It can take one, two, or three arguments.
#example
for i in range(5): # generates numbers from 0 to 4
    print(i)
for i in range(1, 6): # generates numbers from 1 to 5
    print(i)
for i in range(1, 10, 2): # generates odd numbers from 1 to 9
    print(i)

#Modules in python are files that contain Python code. They can define functions, classes, and variables that can be used in other Python programs. We can import modules using the import statement.
#example
import math
print(math.sqrt(16)) # 4.0 returns the square root of 16
print(math.pi) # 3.141592653589793 returns the value of pi
import random
print(random.randint(1, 10)) # returns a random integer between 1 and 10 (inclusive)
import datetime
print(datetime.datetime.now()) # returns the current date and time
import os
print(os.getcwd()) # returns the current working directory
import sys
print(sys.version) # returns the version of Python that is currently being used


#Unpacking in python is a feature that allows us to assign values from a sequence to multiple variables in a single line of code. It can be used with lists, tuples, and other iterable objects.
#example
my_list = [1, 2, 3]
a, b, c = my_list # unpacks the values of the list into variables a, b, and c
print(a) # 1
print(b) # 2
print(c) # 3 

#functions returning values in python are functions that return a value to the caller. They can be used to perform calculations or return data from a function.
#example
def add(x, y):
    return x + y # returns the sum of x and y
result = add(5, 3) # calls the add function and assigns the return value to the variable result
print(result) # 8 

#function returning multiple values in python are functions that return multiple values to the caller. They can be used to return multiple pieces of data from a function.
#example
def get_name_and_age():
    name = "John"
    age = 30
    return name, age # returns a tuple containing the name and age
name, age = get_name_and_age() # unpacks the tuple into variables name and age
print(name) # John
print(age) # 30

# *args in python is a feature that allows us to pass a variable number of arguments to a function. It can be used to create functions that can accept any number of arguments.
#example
def my_function(*args):
    for arg in args:
        print(arg) # prints each argument passed to the function
my_function(1, 2, 3) # calls the function with three arguments

# **kwargs in python is a feature that allows us to pass a variable number of keyword arguments to a function. It can be used to create functions that can accept any number of keyword arguments.
#example
def my_function(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}") # prints each keyword argument passed to the function
my_function(name="John", age=30) # calls the function with two keyword arguments

#Dictionary comprehension in python is a concise way to create dictionaries using a single line of code. It can be used to create dictionaries from lists, tuples, or other iterable objects.
#example
my_list = [1, 2, 3, 4, 5]
my_dict = {x: x**2 for x in my_list} # creates a dictionary where the keys are the elements of the list and the values are the squares of the keys
print(my_dict) # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

#Set comprehension in python is a concise way to create sets using a single line of code. It can be used to create sets from lists, tuples, or other iterable objects.
#example
my_list = [1, 2, 3, 4, 5]
my_set = {x**2 for x in my_list} # creates a set where the elements are the squares of the elements of the list
print(my_set) # {1, 4, 9, 16, 25}

# Generators in python are a way to create iterators in a more concise and memory-efficient way. They can be used to generate a sequence of values on-the-fly without having to store them in memory.
#example
def my_generator():
    for i in range(5):
        yield i # yields the next value in the sequence
for value in my_generator(): # iterates over the values generated by the generator
    print(value) # prints each value generated by the generator

#Decorators in python are a way to modify the behavior of a function or class. They can be used to add functionality to existing functions or classes without having to modify their code.
#example
def my_decorator(func):
    def wrapper():
        print("Before the function is called.")
        func() # calls the original function
        print("After the function is called.")
    return wrapper # returns the wrapper function
@my_decorator # applies the decorator to the function
def my_function():
    print("The function is called.")
my_function() # calls the decorated function

#map in python is a built-in function that allows us to apply a function to each element of an iterable and return a new iterable with the results. It can be used to transform data in a concise and efficient way.
#example
my_list = [1, 2, 3, 4, 5]
def square(x):
    return x**2 # returns the square of x
squared_list = list(map(square, my_list)) # applies the square function to each element of the list and returns a new list with the results
print(squared_list) # [1, 4, 9, 16, 25]

#filter in python is a built-in function that allows us to filter elements of an iterable based on a condition and return a new iterable with the elements that satisfy the condition. It can be used to extract data from a collection in a concise and efficient way.
#example
my_list = [1, 2, 3, 4, 5]
def is_even(x):
    return x % 2 == 0 # returns True if x is even, False otherwise
even_list = list(filter(is_even, my_list)) # filters the list to only include even numbers and returns a new list with the results
print(even_list) # [2, 4]   

#sorted in python is a built-in function that allows us to sort elements of an iterable and return a new sorted iterable. It can be used to order data in a concise and efficient way.
#example
my_list = [5, 2, 3, 1, 4]
sorted_list = sorted(my_list) # sorts the list in ascending order and returns a new list
print(sorted_list) # [1, 2, 3, 4, 5]
sorted_list_desc = sorted(my_list, reverse=True) # sorts the list in descending order and returns a new list
print(sorted_list_desc) # [5, 4, 3, 2, 1]

#any in python is a built-in function that allows us to check if any element of an iterable is True. It can be used to check for the presence of a condition in a collection in a concise and efficient way.
#example
my_list = [0, 1, 2, 3, 4]
print(any(my_list)) # True checks if any element of the list is True

#Remaining points to be covered OOPs concepts
'''
Class
Object
Constructor (__init__)
self
Inheritance
Method overriding
all()
collections.Counter
defaultdict
deque
heapq
itertools
enumerate vs range
Mutable vs immutable
is vs ==
Shallow copy vs deep copy (copy module)
'''

#all in python is a built-in function that allows us to check if all elements of an iterable are True. It can be used to check for the presence of a condition in a collection in a concise and efficient way.
#example
my_list = [1, 2, 3, 4, 5]
print(all(my_list)) # True checks if all elements of the list are True 

#File handling in python is done using the built-in open() function. It allows us to read from and write to files. We can use the with statement to automatically close the file after we are done with it.
#example
try:
    with open("test.txt", "w") as file: # opens the file in write mode
        file.write("Hello World") # writes to the file
except FileNotFoundError:
    print("File not found. Please check the file path and try again.")



