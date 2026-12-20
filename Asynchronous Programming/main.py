import asyncio

# ASYNCHRONOUS PROGRAMMING IN PYTHON

# Asynchronous programming allows multiple tasks to make progress without blocking entire program while waiting.

# async: Defines an asynchronous function.
# await: Waits for an asynchronous operation.
# asyncio: Module for asynchronous programming.
# asyncio.sleep(): Pauses the current coroutine without blocking other tasks.
# asyncio.run(): Starts the main coroutine.
# asyncio.gather(): Runs multiple tasks concurrently.

# Example 1: Simple asynchronous function

async def greet():
    print("Hello!")
    await asyncio.sleep(1)
    print("Welcome to Python!")

# Example 2: Multiple asynchronous tasks

async def task1():
    print("Task 1 started")
    await asyncio.sleep(2)
    print("Task 1 completed")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(1)
    print("Task 2 completed")

# Example 3: Running multiple tasks together

async def main():

    print("----- SIMPLE ASYNC FUNCTION -----")
    await greet()
    print("\n----- MULTIPLE ASYNC TASKS -----")

    # gather() runs both tasks concurrently.
    await asyncio.gather(
        task1(),
        task2()
    )

    print("\nAll tasks completed!")

# Runs the main asynchronous function
asyncio.run(main())
