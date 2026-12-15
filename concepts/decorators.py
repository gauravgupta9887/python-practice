# Write a decorator @log_call that prints "Calling function..." before running a function and "Done!" after it finishes.

def log_call(func):
    def wrapper():
        print("Calling function...")
        func()
        print("Done!")
    return wrapper


@log_call
def say_hello():
    print("Hello!")
say_hello()





# Minute 2–5: Handling Arguments & Preserving Metadata

# Real functions take arguments and return values. Always accept *args, **kwargs in your wrapper, return the result of func(...), and use @functools.wraps(func) so the wrapped function keeps its original __name__ and docstring.
# Exercise 2: Execution Timer
# Create a @timer decorator that measures how long any function takes to run and returns its original result.

import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        print(f"Result: {result}")
        return result
    return wrapper


@timer
def calc(a,b,*args, **kwargs):
    return a+b

print(calc(5,7))
calc(5,9)


# Minute 5–8: Decorators with Arguments (3 Levels Deep)

# To pass arguments to a decorator (like @repeat(3)), add one outer layer: a factory function that takes the decorator arguments and returns the actual decorator.
# Exercise 3: Repeat Execution
# Write a decorator @repeat(times) that runs a function times number of times.

def repeat(times):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator   

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")

# Minute 8–10: Real-World Pattern (Caching / Memoization)

# Decorators shine when managing state across calls using closures.
# Exercise 4: Simple Cache
# Build a @simple_cache decorator that stores results in a dictionary so repeated calls with the same positional arguments return instantly.

def simple_cache(func):
    cache = {}
    def wrapper(*args):
        if args in cache:
            return cache[args]
        result = func(*args)
        cache[args] = result
        return result
    return wrapper

@simple_cache
def square(n):
    return n * n

print(square(4))
print(square(4))

def changecase(func):
  def myinner(*args):
    return func(*args).upper()
  return myinner

@changecase
def myfunction(nam):
  return "Hello " + nam

print(myfunction("John")) 
# python
# def log_call(func):
#     def wrapper():
#         print("Calling function...")
#         func()
#         print("Done!")
#     return wrapper

# @log_call
# def say_hello():
#     print("Hello!")

# say_hello()
# # Output:
# # Calling function...
# # Hello!
# # Done!
# Use code with caution.

# Minute 2–5: Handling Arguments & Preserving Metadata

# Real functions take arguments and return values. Always accept *args, **kwargs in your wrapper, return the result of func(...), and use @functools.wraps(func) so the wrapped function keeps its original __name__ and docstring.
# Exercise 2: Execution Timer
# Create a @timer decorator that measures how long any function takes to run and returns its original result.
# python
# import time
# from functools import wraps

# def timer(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         start = time.perf_counter()
#         result = func(*args, **kwargs)
#         elapsed = time.perf_counter() - start
#         print(f"{func.__name__} took {elapsed:.4f}s")
#         return result
#     return wrapper

# @timer
# def slow_add(a, b):
#     """Adds two numbers slowly."""
#     time.sleep(0.2)
#     return a + b

# print(slow_add(5, 7))       # slow_add took 0.2003s \n 12
# print(slow_add.__name__)    # slow_add (preserved thanks to @wraps)
# Use code with caution.

# Minute 5–8: Decorators with Arguments (3 Levels Deep)

# To pass arguments to a decorator (like @repeat(3)), add one outer layer: a factory function that takes the decorator arguments and returns the actual decorator.
# Exercise 3: Repeat Execution
# Write a decorator @repeat(times) that runs a function times number of times.
# python
# from functools import wraps

# def repeat(times):
#     def decorator(func):
#         @wraps(func)
#         def wrapper(*args, **kwargs):
#             result = None
#             for _ in range(times):
#                 result = func(*args, **kwargs)
#             return result
#         return wrapper
#     return decorator

# @repeat(3)
# def greet(name):
#     print(f"Hi, {name}!")

# greet("Alice")
# # Output:
# # Hi, Alice!
# # Hi, Alice!
# # Hi, Alice!
# Use code with caution.

# Minute 8–10: Real-World Pattern (Caching / Memoization)

# Decorators shine when managing state across calls using closures.
# Exercise 4: Simple Cache
# Build a @simple_cache decorator that stores results in a dictionary so repeated calls with the same positional arguments return instantly.
# python
# from functools import wraps

# def simple_cache(func):
#     cache = {}
#     @wraps(func)
#     def wrapper(*args):
#         if args in cache:
#             print("Fetching from cache...")
#             return cache[args]
#         result = func(*args)
#         cache[args] = result
#         return result
#     return wrapper

# @simple_cache
# def square(n):
#     print("Computing...")
#     return n * n

# print(square(4))  # Computing... \n 16
# print(square(4))  # Fetching from cache... \n 16
# Use code with caution.

# Quick Cheat Sheet

# • 3 Rules of Wrapper Functions: Accept (*args, **kwargs), return func(*args, **kwargs), and decorate the wrapper with @wraps(func).
# • Stacking: Multiple decorators run top-to-bottom on call (@dec1 wraps @dec2 which wraps func).
# • Built-in Favorites: Check out @functools.lru_cache, @property, and @classmethod to see standard library decorators in action.
# Want to keep practicing? Let me know if you'd like:
# A coding challenge (e.g., build a @retry or @rate_limit decorator) where I review your solutionClass-based decorators using __call__ or decorating classes themselvesAsync decorators for async def functions
# Try without personalization
