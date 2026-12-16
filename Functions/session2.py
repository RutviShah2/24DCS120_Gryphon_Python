# FUNCTIONS IN PYTHON - PRACTICAL REVISION
# Simple examples for each function topic.


print("1. DEFINING AND CALLING A FUNCTION")

def greet():
    print("Hello! Welcome to Python functions.")

greet()


print("\n2. PARAMETERS AND ARGUMENTS")

def display(a, b):
    print("a =", a)
    print("b =", b)

display(10, 20)


print("\n3. POSITIONAL ARGUMENTS")

def show_details(name, age):
    print("Name:", name)
    print("Age:", age)

show_details("Rutvi", 20)


print("\n4. DEFAULT PARAMETERS")

def add(a, b=0):
    print("Sum:", a + b)

add(10)
add(10, 5)


print("\n5. KEYWORD ARGUMENTS")

def display_values(a, b, c):
    print("a =", a)
    print("b =", b)
    print("c =", c)

display_values(1, 2, 3)
display_values(b=1, c=2, a=3)


print("\n6. *args - VARIABLE POSITIONAL ARGUMENTS")

def add_all(*args):
    print("args tuple:", args)
    total = 0
    for n in args:
        total = total + n
    print("Total:", total)

add_all(1, 2)
add_all(1, 2, 3)
add_all(1, 2, 3, 4)


print("\n7. **kwargs - VARIABLE KEYWORD ARGUMENTS")

def display_info(**kwargs):
    print("kwargs dictionary:", kwargs)

display_info(b=2, c=3, a=1)
display_info(name="Rutvi", age=20, course="CSE")


print("\n8. RETURN STATEMENT")

def calculate_sum(a, b):
    return a + b

result = calculate_sum(10, 20)
print("Returned result:", result)

def square(number):
    return number * number

print("Square:", square(5))


print("\n9. LOCAL SCOPE")

def local_example():
    message = "This is a local variable."
    print(message)

local_example()
# message is local to local_example().


print("\n10. GLOBAL SCOPE")

college = "CHARUSAT"

def show_college():
    print("Global variable:", college)

show_college()
print("Outside function:", college)


print("\n11. GLOBAL KEYWORD")

count = 0

def update_count():
    global count
    count = count + 1
    print("Count inside function:", count)

update_count()
update_count()
print("Count outside function:", count)


print("\n12. FUNCTION WITHOUT RETURN")

def say_hello():
    print("Hello!")

answer = say_hello()
print("Returned value:", answer)


print("\n13. FUNCTION OVERLOADING")

def show(value):
    print("Value:", value)

show(10)

# A later definition with the same name replaces the earlier one.
def show(value):
    print("New definition:", value)

show("Python")

print("\nTraditional function overloading is not directly supported in Python.")
print("Default parameters, *args and **kwargs allow flexible function calls.")


print("\nFUNCTION REVISION COMPLETED")
