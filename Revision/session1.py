# SESSION 1 - PYTHON BASICS
# Basic Python programs for revision

print("========== 1. HELLO WORLD ==========")
print("Hello, World!")
print("Welcome to Python")


print("\n========== 2. VARIABLES ==========")
name = "Rutvi"
age = 20
height = 5.4
is_student = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Student:", is_student)


print("\n========== 3. DATA TYPES ==========")
integer_value = 10
float_value = 10.5
complex_value = 2 + 3j
string_value = "Python"
boolean_value = True
list_value = [10, 20, 30]
tuple_value = (10, 20, 30)
range_value = range(1, 5)
set_value = {10, 20, 30}
frozenset_value = frozenset({10, 20, 30})
dictionary_value = {"name": "Rutvi", "age": 20}
bytes_value = b"Hello"
bytearray_value = bytearray([65, 66, 67])
memoryview_value = memoryview(bytes_value)
none_value = None

print(integer_value, type(integer_value))
print(float_value, type(float_value))
print(complex_value, type(complex_value))
print(string_value, type(string_value))
print(boolean_value, type(boolean_value))
print(list_value, type(list_value))
print(tuple_value, type(tuple_value))
print(range_value, list(range_value), type(range_value))
print(set_value, type(set_value))
print(frozenset_value, type(frozenset_value))
print(dictionary_value, type(dictionary_value))
print(bytes_value, type(bytes_value))
print(bytearray_value, type(bytearray_value))
print(memoryview_value, type(memoryview_value))
print(none_value, type(none_value))


print("\n========== 4. INPUT AND OUTPUT ==========")
# Uncomment these lines to take input from the user.
# user_name = input("Enter your name: ")
# user_age = int(input("Enter your age: "))
# print("Name:", user_name)
# print("Age:", user_age)

print("Python", "is", "easy", sep="-")
print("This is on the same line", end=" ")
print("because end is a space.")


print("\n========== 5. TYPE CASTING ==========")
text_number = "25"
print(int(text_number), type(int(text_number)))
print(float(text_number), type(float(text_number)))
print(str(100), type(str(100)))
print(bool(1), type(bool(1)))
print(list((1, 2, 3)))
print(tuple([1, 2, 3]))
print(set([1, 1, 2, 3]))


print("\n========== 6. OPERATORS ==========")
a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor division:", a // b)
print("Modulus:", a % b)
print("Power:", a ** b)

print("Equal:", a == b)
print("Not equal:", a != b)
print("Greater than:", a > b)
print("Less than:", a < b)
print("Logical AND:", a > 5 and b < 5)
print("Logical OR:", a < 5 or b < 5)
print("Logical NOT:", not(a > b))

a += 2
print("After += 2:", a)

print("Membership:", 2 in [1, 2, 3])
x = [1, 2]
y = x
print("Identity:", x is y)


print("\n========== 7. CONDITIONAL STATEMENTS ==========")
number = 7

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")


print("\n========== 8. EVEN OR ODD ==========")
number = 14

if number % 2 == 0:
    print("Even number")
else:
    print("Odd number")


print("\n========== 9. GREATEST OF THREE NUMBERS ==========")
a = 12
b = 25
c = 18

if a >= b and a >= c:
    print("Greatest:", a)
elif b >= a and b >= c:
    print("Greatest:", b)
else:
    print("Greatest:", c)


print("\n========== 10. LOOPS ==========")
print("For loop:")
for i in range(1, 6):
    print(i, end=" ")
print()

print("While loop:")
i = 1
while i <= 5:
    print(i, end=" ")
    i += 1
print()

print("Break:")
for i in range(1, 6):
    if i == 4:
        break
    print(i, end=" ")
print()

print("Continue:")
for i in range(1, 6):
    if i == 3:
        continue
    print(i, end=" ")
print()


print("\n========== 11. SUM OF FIRST N NATURAL NUMBERS ==========")
n = 5
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)


print("\n========== 12. FACTORIAL ==========")
n = 5
factorial = 1

for i in range(1, n + 1):
    factorial *= i

print("Factorial:", factorial)


print("\n========== 13. GCD AND LCM ==========")
a = 12
b = 18
x = a
y = b

while y != 0:
    x, y = y, x % y

gcd = x
lcm = (a * b) // gcd

print("GCD:", gcd)
print("LCM:", lcm)


print("\n========== 14. SWAPPING TWO VARIABLES ==========")
a = 10
b = 20

a, b = b, a

print("After swapping:", a, b)


print("\n========== 15. STRINGS ==========")
text = "Python Programming"

print("String:", text)
print("First character:", text[0])
print("Last character:", text[-1])
print("Slicing:", text[0:6])
print("Length:", len(text))
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("Capitalize:", text.capitalize())
print("Title:", text.title())
print("Replace:", text.replace("Python", "Java"))
print("Find:", text.find("Pro"))
print("Count:", text.count("m"))
print("Starts with Python:", text.startswith("Python"))
print("Ends with ing:", text.endswith("ing"))
print("Strip:", "  hello  ".strip())
print("Split:", "red,green,blue".split(","))
print("Join:", "-".join(["red", "green", "blue"]))


print("\n========== 16. LISTS ==========")
numbers = [10, 20, 30, 40]
print("Original:", numbers)
print("First item:", numbers[0])
print("Last item:", numbers[-1])
print("Slice:", numbers[1:3])

numbers.append(50)
numbers.insert(1, 15)
numbers.extend([60, 70])
print("After adding:", numbers)

numbers.remove(30)
removed = numbers.pop()
print("After removing:", numbers)
print("Popped value:", removed)

numbers[0] = 5
print("After updating:", numbers)
print("Length:", len(numbers))
print("Count of 20:", numbers.count(20))
print("Index of 40:", numbers.index(40))
print("Sorted copy:", sorted(numbers))
numbers.reverse()
print("Reversed:", numbers)

del numbers[0]
print("After del:", numbers)


print("\n========== 17. ARRAYS ==========")
from array import array

arr = array('i', [10, 20, 30, 40])
print("Original array:", arr)

arr.append(50)
arr.insert(1, 15)
print("After adding:", arr)

arr.remove(30)
print("After removing:", arr)
print("First item:", arr[0])


print("\n========== 18. TUPLES ==========")
my_tuple = (10, 20, 30, 20)

print("Tuple:", my_tuple)
print("First item:", my_tuple[0])
print("Last item:", my_tuple[-1])
print("Slice:", my_tuple[1:3])
print("Length:", len(my_tuple))
print("Count of 20:", my_tuple.count(20))
print("Index of 30:", my_tuple.index(30))

single_item_tuple = (5,)
print("Single-item tuple:", single_item_tuple)


print("\n========== 19. SETS ==========")
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print("Set A:", set_a)
print("Set B:", set_b)
print("Union:", set_a.union(set_b))
print("Intersection:", set_a.intersection(set_b))
print("Difference:", set_a.difference(set_b))
print("Symmetric difference:", set_a.symmetric_difference(set_b))

set_a.add(7)
set_a.update([8, 9])
set_a.discard(2)
print("Updated set:", set_a)


print("\n========== 20. FROZEN SET ==========")
my_frozenset = frozenset([1, 2, 2, 3, 4])
print("Frozenset:", my_frozenset)
print("Union:", my_frozenset.union({4, 5, 6}))
print("Intersection:", my_frozenset.intersection({2, 3, 5}))


print("\n========== 21. DICTIONARIES ==========")
student = {
    "name": "Rutvi",
    "age": 20,
    "course": "CSE"
}

print("Dictionary:", student)
print("Name:", student["name"])
print("Safe access:", student.get("marks", "Not available"))

student["age"] = 21
student["city"] = "Anand"
print("After adding and updating:", student)

print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

for key, value in student.items():
    print(key, ":", value)

student.pop("city")
print("After pop:", student)

student.setdefault("semester", 5)
print("After setdefault:", student)


print("\n========== 22. DELETING ELEMENTS ==========")
sample_list = [10, 20, 30, 40]
del sample_list[1]
print("List after del:", sample_list)

sample_list.remove(40)
print("List after remove:", sample_list)

sample_list.pop()
print("List after pop:", sample_list)

sample_set = {1, 2, 3}
sample_set.discard(2)
print("Set after discard:", sample_set)

sample_dictionary = {"a": 1, "b": 2}
del sample_dictionary["a"]
print("Dictionary after del:", sample_dictionary)


print("\n========== 23. FUNCTIONS ==========")
def greet(person):
    return "Hello, " + person

print(greet("Rutvi"))


def add(num1, num2):
    return num1 + num2

print("Addition:", add(10, 20))


print("\n========== 24. COMMENTS AND INDENTATION ==========")
# This is a single-line comment.
if True:
    print("This statement is inside the if block.")
    print("Both statements use the same indentation.")


print("\n========== 25. EXCEPTION HANDLING ==========")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("A number cannot be divided by zero.")
finally:
    print("Finally block always executes.")


print("\n========== REVISION COMPLETED ==========")
