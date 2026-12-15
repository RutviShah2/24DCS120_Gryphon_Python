"""SESSION 1 - PYTHON BASICS
Complete Theory Notes for Revision

1. INTRODUCTION TO PYTHON
Python is a high-level, general-purpose programming language. Its syntax is simple and readable. It is used in web development, automation, data analysis, artificial intelligence, machine learning and many other fields. Python is interpreted, open-source and portable.

2. STATICALLY TYPED AND DYNAMICALLY TYPED LANGUAGES
A statically typed language checks or determines variable types before the program runs. Types are generally declared or determined in advance. Examples include C, C++ and Java.
A dynamically typed language determines the type of a value while the program is running. The programmer does not need to declare a variable's type separately. Python is dynamically typed.
Python is also strongly typed. It does not automatically perform every operation between unrelated data types.

3. INDENTATION
Indentation means spaces at the beginning of a line. Python uses indentation to identify blocks of code, such as the body of if statements, loops, functions and classes. Four spaces are commonly used for one indentation level. Incorrect indentation can cause an IndentationError.

4. COMMENTS
Comments are notes written in a program to explain the code. Python ignores comments during execution. A single-line comment begins with #. Comments make code easier to read and maintain.

5. VARIABLES AND CONSTANTS
A variable is a name that refers to a value. Python does not require an explicit data type declaration when creating a variable. A constant is a value that should not change during a program. Python does not enforce constants, but uppercase names are commonly used by convention.
Variable naming rules:
- Names can contain letters, digits and underscores.
- Names cannot begin with a digit.
- Spaces are not allowed.
- Python keywords cannot be used as variable names.
- Names are case-sensitive; age and Age are different.

6. BUILT-IN DATA TYPES
A data type describes the kind of value stored or referenced.

A. Numeric types
- int: whole numbers, positive, negative or zero, such as 10 or -4.
- float: numbers with decimal points, such as 3.14.
- complex: numbers with real and imaginary parts, such as 2+3j.

B. Boolean type
- bool: represents either True or False. It is commonly used in conditions and comparisons.

C. Text type
- str: a sequence of characters, such as "Python". Strings are immutable.

D. Sequence types
- list: ordered and mutable collection. It allows duplicate values and can contain different data types.
- tuple: ordered and immutable collection. It allows duplicate values.
- range: represents a sequence of integers, commonly used with loops. The stop value is excluded.

E. Mapping type
- dict: stores data as key-value pairs. Keys are unique and must be hashable. Dictionaries are mutable.

F. Set types
- set: unordered collection of unique elements. It is mutable and does not support indexing.
- frozenset: immutable version of a set. It stores unique elements and cannot be changed after creation.

G. Binary types
- bytes: immutable sequence of bytes.
- bytearray: mutable sequence of bytes.
- memoryview: provides a view of binary data without copying the underlying data.

H. None type
- NoneType: the type of the special value None. It represents the absence of a value.

The type() function is used to identify the type of a value.

7. MUTABLE AND IMMUTABLE DATA TYPES
Mutable objects can be changed after they are created. Examples include lists, dictionaries, sets and bytearrays.
Immutable objects cannot be changed after creation. Examples include integers, floats, booleans, strings, tuples, bytes, frozensets and ranges.
When an immutable value appears to be changed, Python creates or refers to another object rather than modifying that original object.

8. INPUT AND OUTPUT
print() displays information. input() accepts information from the user. input() returns a string by default, so numeric input must be converted when needed. print() supports sep to set the separator between values and end to control what is printed at the end.

9. TYPE CASTING
Type casting means converting a value from one data type to another. Common conversion functions include int(), float(), str(), bool(), list(), tuple(), set(), dict() and bytes(). Not every conversion is possible; invalid conversions can cause ValueError or TypeError.

10. OPERATORS
Arithmetic operators: + addition, - subtraction, * multiplication, / division, // floor division, % remainder, ** power.
Comparison operators: == equal, != not equal, > greater than, < less than, >= greater than or equal, <= less than or equal.
Logical operators: and (both conditions true), or (at least one condition true), not (reverses the logical result).
Assignment operators include =, +=, -=, *=, /=, //=, %= and **=.
Membership operators are in and not in.
Identity operators are is and is not. Membership checks whether a value is present in a collection. Identity checks whether two references point to the same object.

11. CONDITIONAL STATEMENTS
Conditional statements allow a program to make decisions. if runs a block when its condition is True. elif checks another condition when earlier conditions are False. else runs when none of the previous conditions are True. Indentation identifies each block.

12. LOOPS
Loops repeat a block of statements. A for loop commonly iterates over a sequence or other iterable. A while loop repeats while its condition remains True. range() produces a sequence of numbers; its stop value is not included.
Loop control statements:
- break terminates the loop.
- continue skips the remaining statements in the current iteration.
- pass is a placeholder that performs no action.

13. BASIC NUMBER-RELATED CONCEPTS
Even and odd numbers are identified using the remainder after division by 2. A greatest-number comparison identifies the largest value among given numbers. The sum of natural numbers is the total obtained by adding the numbers in a range.
The factorial of a non-negative integer is the product of all positive integers up to that number. Zero factorial is 1.
GCD is the greatest positive integer that divides two integers without a remainder. The Euclidean algorithm finds GCD using repeated remainder operations.
LCM is the smallest positive integer that is a multiple of both given positive integers. For two positive integers, LCM multiplied by GCD equals their product.
Swapping means exchanging the values of two variables.

14. STRINGS
A string is a sequence of characters written using single, double or triple quotes. Indexing starts from 0; negative indexing accesses characters from the end. Slicing obtains part of a string. Strings are immutable, so individual characters cannot be changed directly after creation.
Common string methods:
- len(): returns the number of characters.
- upper() and lower(): change letter case in the returned string.
- capitalize(): makes the first character uppercase.
- title(): makes the first character of each word uppercase.
- strip(): removes whitespace from the beginning and end.
- lstrip() and rstrip(): remove whitespace from the left or right.
- replace(): replaces a selected part.
- find(): searches for a substring.
- count(): counts occurrences of a substring.
- split(): separates a string into a list.
- join(): joins strings using a chosen separator.
- startswith() and endswith(): check the beginning or ending of a string.

15. LISTS
A list is an ordered and mutable collection. It can contain duplicate values and different data types. Elements are accessed using indexing and slicing.
Common list methods:
- append(): adds an element at the end.
- insert(): adds an element at a selected position.
- extend(): adds elements from another iterable.
- remove(): removes the first matching value.
- pop(): removes and returns an element.
- sort(): sorts the list.
- reverse(): reverses the list.
- copy(): creates a shallow copy.
- count(): counts occurrences of a value.
- index(): returns the position of a value.
- clear(): removes all elements.
The del statement can also delete an element or a section of a list.

16. TUPLES
A tuple is an ordered and immutable collection. It can contain duplicate values and different data types. Tuple elements can be accessed using indexing and slicing. count() counts occurrences of a value, and index() gives the position of a value.
A tuple with one element needs a comma after the element. Parentheses are commonly used to write tuples.

17. SETS
A set is an unordered collection of unique elements. Duplicate values are not stored as separate elements. Sets are mutable but do not support indexing.
Set operations:
- Union: combines elements from sets.
- Intersection: returns common elements.
- Difference: returns elements present in one set but not the other.
- Symmetric difference: returns elements present in either set but not both.
Common methods include add(), update(), remove(), discard(), pop(), copy() and clear(). Sets do not store unhashable elements such as lists or dictionaries.

18. FROZEN SETS
A frozenset is an immutable set. It stores unique elements and supports set operations such as union and intersection. Since it is immutable, elements cannot be added or removed after creation. A frozenset can be used as a dictionary key if its elements are hashable.

19. DICTIONARIES
A dictionary stores information in key-value pairs. Keys are unique and must be hashable. Values can be of any data type. Dictionaries preserve insertion order and are mutable.
Important dictionary methods:
- keys(): returns the dictionary's keys.
- values(): returns the dictionary's values.
- items(): returns key-value pairs.
- get(): accesses a value safely.
- update(): adds or changes entries.
- pop(): removes an entry using its key.
- popitem(): removes and returns the most recently inserted pair.
- setdefault(): returns a key's value, adding it if missing.
- copy(): creates a shallow copy.
- clear(): removes all entries.
Dictionary keys are unique. If a key is assigned again, its value is updated.

20. ARRAYS
An array stores multiple values of a specified data type. Python's array module provides arrays that generally store values of the same type. Lists are more flexible because they can contain values of different types. Arrays can be useful when many values of the same basic type are stored.

21. DELETING ELEMENTS
 del can delete variables, list elements, list slices or dictionary entries. remove() removes a matching list value. pop() removes and returns an element. clear() removes all elements. For sets, discard() does not raise an error if the item is absent, while remove() does.

22. FUNCTIONS
A function is a reusable block of code that performs a task. Functions divide a program into smaller, manageable parts. def defines a function. Parameters are names in the function definition; arguments are values passed when it is called. return sends a result back to the caller. Python has built-in functions such as print(), input(), len(), type(), int() and range(). Programmers can also define their own functions.

23. BASIC ERROR HANDLING
An exception is an error that occurs while a program is running. The try block contains code that may cause an exception. The except block handles a specified exception. The finally block runs whether an exception occurs or not. The else block in exception handling runs when no exception occurs in the try block. Error handling helps a program respond to unexpected situations.

24. COMMON PYTHON ERRORS
- SyntaxError: code does not follow Python syntax.
- IndentationError: indentation is missing or incorrect.
- NameError: a name or variable is not defined.
- TypeError: an operation is applied to an unsuitable type.
- ValueError: a value has an unsuitable format or value.
- IndexError: a sequence index is outside the valid range.
- KeyError: a dictionary key does not exist.
- ZeroDivisionError: division by zero is attempted.
- ImportError: an imported module or name cannot be found or loaded.
- AttributeError: an object does not have the requested attribute.

25. IMPORTANT DIFFERENCES
List and tuple: a list is mutable; a tuple is immutable. Both are ordered and allow duplicates.
List and set: a list is ordered and allows duplicates; a set stores unique elements and does not support indexing.
Set and dictionary: a set stores unique elements; a dictionary stores key-value pairs.
Set and frozenset: a set is mutable; a frozenset is immutable.
remove() and pop(): remove() deletes a specified value from a list; pop() removes and returns an element by position, or the last element by default.
== and is: == compares values; is checks object identity.

26. GENERAL PYTHON FEATURES
Python is dynamically typed and strongly typed. It is case-sensitive. Indentation defines code blocks. Variables do not need explicit type declarations. Sequence indexing starts from zero. Strings and tuples are immutable. Lists and dictionaries are mutable. Sets contain unique elements. Dictionaries store key-value pairs. Python supports procedural, object-oriented and functional programming styles.

END OF SESSION 1 THEORY
"""
