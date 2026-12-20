# ==========================================
# 1. ITERATORS IN PYTHON
# ==========================================

# An iterator is an object that allows us to access elements one by one.
# iter() creates an iterator.
# next() returns the next element.
# __iter__() initializes the iterator.
# __next__() returns the next value.
# StopIteration stops the iteration.

print("----- ITERATORS -----")

class MyIterator:

    def __iter__(self):
        self.num = 1
        return self

    def __next__(self):
        if self.num <= 5:
            value = self.num
            self.num += 1
            return value
        else:
            raise StopIteration

obj = MyIterator()

for i in obj:
    print(i)


# ==========================================
# 2. GENERATORS IN PYTHON
# ==========================================

# A generator is a special function that generates values one at a time.
# It uses the yield keyword instead of return.
# yield pauses the function and remembers its state.
# Generators save memory because they do not
# need to store all values at once.

print("\n----- GENERATORS -----")

def my_generator():

    for i in range(1, 6):
        yield i

gen = my_generator()

for num in gen:
    print(num)


# ==========================================
# 3. DECORATORS IN PYTHON
# ==========================================

# A decorator is a function that adds extra functionality to another function without
# changing its original code.
# @decorator is used to apply a decorator.
# wrapper() contains the additional functionality.
# func() calls the original function.

print("\n----- DECORATORS -----")

def my_decorator(func):

    def wrapper():

        print("Before function execution")

        func()

        print("After function execution")

    return wrapper


@my_decorator
def display():
    print("Hello World!")

display()