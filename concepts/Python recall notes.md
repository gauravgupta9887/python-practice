# Python recall notes

Dec 21, 2026 · @Apoorv Agarwal

## How to use these notes

Each section starts with questions. Answer them aloud or on paper before reading further, then read the section to check yourself. About five minutes a topic is enough.

- **Covered so far:** async and await, asyncio versus threading versus multiprocessing, the GIL, decorators, generators and iterators.
- **Depth:** enough to explain the idea, write a small example, and name the usual mistakes. That is what an interviewer checks.
- **In the log:** press Remembered only if you answered the questions without looking. Otherwise press Forgot, and the topic comes back sooner.
- **Code:** every example here was run, and the output shown is the real output.

## Async and await

Async code lets one thread handle many tasks that spend their time waiting on the network, disk or a database. `await` marks the point where a task says “I am waiting, run something else”.

### Answer first

1. What does `await` do?
2. What do you get when you call an `async def` function without `await`?
3. Three calls each wait 1 second. Why does `asyncio.gather` finish them in 1 second and not 3?
4. What happens if you call `time.sleep(1)` or `requests.get(...)` inside an `async def`?

### How it works

1. `async def` defines a coroutine function. Calling it runs nothing; it returns a coroutine object.
2. The event loop runs one task at a time, on one thread.
3. When a task reaches `await`, it pauses and the loop runs another task that is ready.
4. When the thing it was waiting for finishes, the task becomes ready and continues from the same line.

So tasks never run at the same instant. They take turns, and they only switch at `await`.

### What a coroutine object is

Calling an `async def` function does not run it. It hands back a coroutine object: that one call, with its arguments, set up and waiting to be run. The body runs only when something runs the object, which means `await` inside async code or `asyncio.run` at the top.

```python
import asyncio

async def greet(name):
    print("running for", name)
    return "hello " + name

c = greet("Gaurav")              # calling it: the body does NOT run
print("after the call")
print(type(c).__name__)
result = asyncio.run(c)          # now the body runs
print(result)
```

```text
after the call
coroutine
running for Gaurav
hello Gaurav
```

“after the call” prints before “running for Gaurav”, which shows the call alone ran nothing.

| What you write | What you get |
| --- | --- |
| `greet("B")` | A coroutine object. Nothing has run. |
| `await greet("B")` | The body runs, and you get `"hello B"` |

It is the same idea as a generator: calling a generator function also runs nothing and hands back an object that runs later.

### Worked example

```python
import asyncio, time

async def fetch(name, seconds):
    print(f"{name} start")
    await asyncio.sleep(seconds)     # stands in for a network call
    print(f"{name} done")
    return name

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(fetch("a", 1), fetch("b", 1), fetch("c", 1))
    print(results, round(time.perf_counter() - start), "second")

asyncio.run(main())
```

```text
a start
b start
c start
a done
b done
c done
['a', 'b', 'c'] 1 second
```

All three start before any finishes, because each one gives up its turn at `await`:

```text
time      0 s                              1 s
task a    start --- waiting -------------- done
task b      start --- waiting ------------ done
task c        start --- waiting ---------- done
loop      runs a, b, c in turn, then sleeps until the waits finish
```

The same three calls written three other ways, timed:

| How it is written | Time | Why |
| --- | --- | --- |
| `await fetch(...)` three times in a loop | 3 seconds | Each call finishes before the next starts |
| `gather`, but with `time.sleep(1)` inside | 3 seconds | A blocking call never gives up its turn, so the loop is stuck |
| `gather` with `asyncio.to_thread(blocking_function)` | 1 second | The blocking call runs in a thread, and the loop stays free |

### Where you will meet it

- **FastAPI:** an `async def` endpoint runs on the event loop. A plain `def` endpoint runs in a thread pool. A blocking database driver inside an `async def` endpoint freezes every other request on that worker.
- **LLM calls:** calling several models or tools at once with `asyncio.gather`.

### Common mistakes

- Forgetting `await`. You get a coroutine object instead of the result, and a “coroutine was never awaited” warning.
- Calling blocking code (`time.sleep`, `requests`, a sync database driver, heavy computation) inside `async def`.
- Awaiting independent calls one by one when `gather` could run them together.

## asyncio, threading or multiprocessing

Choose by what the work spends its time on. Waiting on the network, disk or a database is I/O-bound: use asyncio or threads. Computing is CPU-bound: use processes.

### Answer first

1. You need to make 1,000 HTTP calls. Which of the three do you use, and why?
2. You need to resize 1,000 images. Which do you use, and why?
3. Why do threads not speed up CPU-heavy Python code?
4. What does a process cost that a thread does not?

### The three side by side

|  | asyncio | threading | multiprocessing |
| --- | --- | --- | --- |
| Runs on | One thread | Many threads, one running Python at a time | Many processes, one per core |
| Good for | Many I/O waits, with async libraries | I/O waits, with blocking libraries | CPU-heavy work |
| Switches tasks | Only at `await` | Whenever the OS decides | Runs truly in parallel |
| Cost per task | Very small | A thread each | A whole interpreter each; data is pickled between them |
| Main risk | One blocking call freezes everything | Race conditions, so shared data needs locks | Start-up time and memory |

### How to choose

1. Is the work computing or waiting? Parsing, image work and number crunching are computing. HTTP calls, database queries and file reads are waiting.
2. Computing: use `ProcessPoolExecutor`.
3. Waiting, and the library is async (`httpx`, `asyncpg`): use asyncio.
4. Waiting, and the library is blocking (`requests`, a sync driver): use `ThreadPoolExecutor`, or `asyncio.to_thread` from async code.

### Worked example

The same CPU-heavy function run three ways, plus one waiting job, on a 2-core machine with Python 3.13:

```python
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def count(n):                        # CPU-bound
    total = 0
    for i in range(n):
        total += i
    return total

def wait(seconds):                   # I/O-bound stand-in
    time.sleep(seconds)
    return seconds

def timed(pool_class, func, jobs):
    start = time.perf_counter()
    with pool_class(max_workers=2) as pool:
        list(pool.map(func, jobs))
    return round(time.perf_counter() - start, 1)

if __name__ == "__main__":
    cpu_jobs = [20_000_000, 20_000_000]
    print("CPU work, 2 threads:  ", timed(ThreadPoolExecutor, count, cpu_jobs))
    print("CPU work, 2 processes:", timed(ProcessPoolExecutor, count, cpu_jobs))
    print("Waiting, 2 threads:   ", timed(ThreadPoolExecutor, wait, [1, 1]))
```

| Run | Time | Reading |
| --- | --- | --- |
| CPU work, one after another | 0.9 s | The baseline |
| CPU work, 2 threads | 1.3 s | Slower than the baseline: the threads take turns and pay for switching |
| CPU work, 2 processes | 0.5 s | About half: each process has its own core |
| Two 1-second waits, 2 threads | 1.0 s | The waits overlap, so threads help here |

The exact times change from machine to machine. The pattern does not.

### Common mistakes

- Using threads to speed up computation. They do not, as the second row shows.
- Using processes for I/O. It works, but costs far more memory than asyncio or threads.
- Forgetting `if __name__ == "__main__":` with multiprocessing, which breaks on macOS and Windows.

## The GIL

The Global Interpreter Lock lets only one thread run Python code at a time inside one process. Threads therefore do not speed up computation, but they do speed up waiting, because a thread releases the lock while it waits.

### Answer first

1. What is the GIL, in one sentence?
2. Why does it exist?
3. When does a thread release it?
4. Does the GIL make your own code thread-safe?
5. How does a FastAPI service use all the cores of a machine?

### How it works

- **Why it exists:** CPython tracks memory by counting references to each object. One lock around the interpreter keeps those counts correct without a lock on every object, which keeps single-threaded code fast.
- **When it is released:** during blocking I/O (network, file, `time.sleep`), inside many C extensions such as NumPy while they compute, and every 5 milliseconds so another thread gets a turn.
- **What it does not do:** protect your data. `counter += 1` is several steps, and another thread can run between them. Shared data still needs a lock.

```text
CPU-bound, 2 threads in 1 process: they take turns
thread 1   [run]      [run]      [run]
thread 2        [run]      [run]      [run]
total time is about the same as one thread, or a little worse

I/O-bound, 2 threads: the waits overlap
thread 1   [run][ waiting on network ........ ][run]
thread 2        [run][ waiting on network ........ ][run]
total time is about one wait, not two
```

The timings in the section above show both cases: CPU work in 2 threads took 1.3 s against 0.9 s for one after another, and two 1-second waits in 2 threads took 1.0 s.

### Objects, references and the count

A reference is a memory address stored in a name, a list slot or an attribute. The count lives inside the object and says how many such addresses point to it. When it reaches 0, the object is freed at once.

```python
import sys

a = [1, 2, 3]                       # the list object is created
print(hex(id(a)))                   # where it lives in memory
print(sys.getrefcount(a) - 1)       # 1: only the name a points to it

b = a                               # a second name for the same object
print(a is b)                       # True
print(sys.getrefcount(a) - 1)       # 2

box = [a]                           # a list slot points to it too
print(sys.getrefcount(a) - 1)       # 3

del b                               # one reference removed
box.clear()                         # another removed
print(sys.getrefcount(a) - 1)       # 1
```

```text
0x7f560fe08c40
1
True
2
3
1
```

`sys.getrefcount` reports one extra, because passing the object to the function is itself a temporary reference. The address will differ on every run.

Changing the count takes three steps: read it, add one, write it back. Without a lock, two threads can interleave those steps:

| Step | Thread A | Thread B | Count stored | References that really exist |
| --- | --- | --- | --- | --- |
| Start |  |  | 2 | 2 |
| 1 | Reads 2 |  | 2 | 2 |
| 2 |  | Reads 2 | 2 | 2 |
| 3 | Writes 3 |  | 3 | 3 |
| 4 |  | Writes 3 | 3 | 4 |

The count now says 3 while 4 references exist. After three of them are dropped the count reaches 0 and the object is freed, but one reference still points at it, and using it crashes the program. The GIL prevents this by letting only one thread run these steps at a time.

### Why your own data still needs a lock

The GIL makes each single step safe. It does not keep several of your steps together. Python can switch threads between any two of your steps, and always does at a wait.

```python
import threading, time

balance = 100

def withdraw(amount):
    global balance
    if balance >= amount:            # step 1: check
        time.sleep(0.01)             # stands in for a database or network call
        balance -= amount            # step 2: act

t1 = threading.Thread(target=withdraw, args=(80,))
t2 = threading.Thread(target=withdraw, args=(80,))
t1.start(); t2.start(); t1.join(); t2.join()
print(balance)
```

```text
-60
```

| Order | Thread 1 | Thread 2 | Balance |
| --- | --- | --- | --- |
| 1 | Checks 100 >= 80: yes |  | 100 |
| 2 | Waits, releasing the GIL | Checks 100 >= 80: yes | 100 |
| 3 |  | Waits | 100 |
| 4 | Subtracts 80 |  | 20 |
| 5 |  | Subtracts 80 | -60 |

Both threads passed the check before either one subtracted. The fix is a lock around the check and the change together:

```python
lock = threading.Lock()

def safe_withdraw(amount):
    global balance
    with lock:                       # only one thread at a time in this block
        if balance >= amount:
            time.sleep(0.01)
            balance -= amount
```

With the lock the result is 20: the second thread waits, then sees a balance of 20 and does not withdraw.

- **Safe without a lock:** one operation on a built-in, such as `items.append(x)` or `d[key] = value`.
- **Needs a lock:** any check followed by a change, or read, compute, write, on data that several threads share.

### What it means for a backend service

- **Use all cores with processes:** run several workers, for example `uvicorn app:app --workers 4`. Each worker is its own process with its own GIL.
- **Handle many requests inside one worker with async or threads:** request handling is mostly waiting on the database and other services.
- **Keep heavy computation out of the request:** PDF parsing or CPU embedding in a thread blocks the other threads. Send it to a process pool or a task queue.
- **Native libraries are the exception:** NumPy and PyTorch release the GIL while they compute, so threads can help there.

### Good to know

Since Python 3.13 there is a separate free-threaded build with the GIL turned off. The default build still has the GIL, and that is what almost every production service runs ([Python docs](https://docs.python.org/3.15/howto/free-threading-python.html)).

### Common mistakes

- Saying “Python cannot do concurrency”. It can, for I/O. It cannot run Python code in parallel on threads.
- Saying “the GIL makes my code thread-safe”. It protects the interpreter, not your data.
- Saying “threads are useless in Python”. They are the right tool for blocking I/O.

## Decorators

A decorator is a function that takes a function and returns a new one, usually the original wrapped with extra behaviour. Writing `@log_calls` above `def add` means exactly `add = log_calls(add)`.

### Answer first

1. What is a decorator, in one sentence?
2. What does `@log_calls` above `def add` expand to?
3. Why do you put `@functools.wraps(func)` on the wrapper?
4. How is a decorator that takes arguments, such as `@retry(times=3)`, built?

### How it works

1. Python defines the function `add` as usual.
2. It calls `log_calls(add)`, which builds `wrapper` and returns it.
3. The name `add` now points to `wrapper`.
4. Calling `add(2, 3)` runs `wrapper`, which does its extra work and calls the original.

### Worked example

```python
import functools

def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"calling {func.__name__}{args}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@log_calls
def add(a, b):
    return a + b

add(2, 3)
print(add.__name__)
```

```text
calling add(2, 3)
add returned 5
add
```

The last line prints `add` because of `functools.wraps`. Without it, it prints `wrapper`, and the function loses its name, docstring and signature.

### A decorator with arguments

Add one more level. `retry(times=3)` runs first and returns the real decorator, so `@retry(times=3)` means `flaky = retry(times=3)(flaky)`.

```python
def retry(times):                          # level 1: takes the arguments
    def decorator(func):                   # level 2: takes the function
        @functools.wraps(func)
        def wrapper(*args, **kwargs):      # level 3: runs on every call
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ValueError:
                    print(f"attempt {attempt} failed")
            raise RuntimeError("all attempts failed")
        return wrapper
    return decorator

calls = 0

@retry(times=3)
def flaky():
    global calls
    calls += 1
    if calls < 3:
        raise ValueError("not yet")
    return "ok"

print(flaky())
```

```text
attempt 1 failed
attempt 2 failed
ok
```

### Where you will meet it

- **FastAPI:** `@app.get("/items")` registers the function as a route.
- **pytest:** `@pytest.fixture` and `@pytest.mark.parametrize`.
- **Standard library:** `@functools.lru_cache`, `@property`, `@staticmethod`, `@contextlib.contextmanager`.

### Common mistakes

- Forgetting `return result` in the wrapper, so the decorated function returns `None`.
- Forgetting `functools.wraps`, which breaks tools that read the function’s name or signature.
- Wrapping an `async def` function with a plain wrapper that does not `await` it.

## Generators and iterators

An iterator hands out one value at a time. A generator is the short way to write one: a function with `yield` that pauses at each `yield` and continues from that line on the next request.

### Answer first

1. What is the difference between an iterable and an iterator?
2. What does `yield` do that `return` does not?
3. Why does a generator use so little memory?
4. What happens when you loop over the same generator a second time?

### How it works

- **Iterable:** anything you can loop over, such as a list. `iter(thing)` gives you an iterator for it.
- **Iterator:** remembers a position. `next(it)` returns the next value and raises `StopIteration` at the end.
- **A `for` loop** calls `iter()` once, then `next()` until `StopIteration`.
- **A generator function** runs nothing when called. It returns a generator object, and each `next()` runs the body up to the next `yield`.

### Worked example

```python
def countdown(n):
    print("start")
    while n > 0:
        yield n
        n -= 1
    print("done")

gen = countdown(2)
print("created")
print(next(gen))
print(next(gen))
try:
    next(gen)
except StopIteration:
    print("StopIteration")
```

```text
created
start
2
1
done
StopIteration
```

“created” prints before “start”: calling `countdown(2)` did not run the body.

| Call | What runs | Result |
| --- | --- | --- |
| `countdown(2)` | Nothing | A generator object |
| first `next(gen)` | Prints “start”, reaches `yield n` with n = 2, pauses | 2 |
| second `next(gen)` | Continues: n becomes 1, loops, reaches `yield n`, pauses | 1 |
| third `next(gen)` | Continues: n becomes 0, loop ends, prints “done”, function ends | `StopIteration` |

### Why it saves memory

A list holds every value at once. A generator holds only where it is.

```python
import sys
squares_list = [n * n for n in range(1_000_000)]     # square brackets: a list
squares_gen = (n * n for n in range(1_000_000))      # round brackets: a generator
print(sys.getsizeof(squares_list), sys.getsizeof(squares_gen))
print(sum(squares_gen), sum(squares_gen))
```

```text
8448728 200
333332833333500000 0
```

The list object takes about 8 MB and the generator 200 bytes. The second `sum` is 0 because the generator was already used up.

### Chaining generators

Each stage pulls one item at a time from the stage before it, so a file of any size can be processed without loading it.

```python
def only_errors(lines):
    for line in lines:
        if "ERROR" in line:
            yield line

def messages(lines):
    for line in lines:
        yield line.split(" ", 1)[1]

log = ["INFO started", "ERROR disk full", "INFO ok", "ERROR timeout"]
print(list(messages(only_errors(log))))
```

```text
['disk full', 'timeout']
```

### Where you will meet it

- **FastAPI:** a dependency with `yield` (code before it is setup, code after it is cleanup), and `StreamingResponse`.
- **LLM work:** streaming tokens as they arrive.
- **pytest:** fixtures that `yield`.

### Common mistakes

- Looping over a generator twice. The second loop gets nothing.
- Calling `len()` on a generator or indexing it. Neither works; convert to a list if you need them.
- Expecting the body to run when the function is called. Nothing runs until the first `next()`.

## Context managers

A context manager runs setup code when a `with` block starts and cleanup code when the block ends, even if the block raises an error.

### Answer first

1. What does `with` guarantee?
2. Which two methods make a class usable in `with`?
3. What is the shortest way to write your own context manager?
4. What does `contextlib.closing` do?

### How it works

1. `with X as y:` calls `X.__enter__()` and gives what it returns to `y`.
2. The block runs.
3. When the block ends, for any reason, Python calls `X.__exit__(...)`. This is the guarantee: cleanup always runs.
4. If the block raised an error, `__exit__` receives it. Returning False, or nothing, lets the error continue. Returning True hides it.

### Worked example: a class

```python
class Timer:
    def __enter__(self):
        print("enter: start the clock")
        return self
    def __exit__(self, exc_type, exc, tb):
        print("exit: stop the clock, error seen:", exc_type.__name__ if exc_type else None)
        return False                      # do not hide the error

with Timer():
    print("inside the block")

try:
    with Timer():
        raise ValueError("boom")
except ValueError:
    print("the error still reached the caller")
```

```text
enter: start the clock
inside the block
exit: stop the clock, error seen: None
enter: start the clock
exit: stop the clock, error seen: ValueError
the error still reached the caller
```

The second run shows the guarantee: the block raised, `__exit__` still ran, and the error carried on to the caller.

### The short way: `@contextmanager`

Write a generator with one `yield`. Code before the `yield` is setup, code after it is cleanup, and `try`/`finally` makes the cleanup run even when the block fails.

```python
from contextlib import contextmanager

@contextmanager
def opened(name):
    print("setup", name)
    try:
        yield name.upper()                # this value goes to the name after "as"
    finally:
        print("cleanup", name)

with opened("db") as conn:
    print("using", conn)
```

```text
setup db
using DB
cleanup db
```

### `contextlib.closing`

Some objects have a `close()` method but cannot be used in `with`. `closing(obj)` wraps one so that `close()` is called when the block ends.

```python
from contextlib import closing

class Connection:
    def close(self):
        print("closed")

with closing(Connection()) as c:
    print("working")
```

```text
working
closed
```

### Where you will meet it

- **Files and sockets:** `with open(path) as f:`.
- **Databases:** a session or transaction that commits or rolls back when the block ends.
- **Locks:** `with lock:` in threaded code.
- **FastAPI and pytest:** a dependency or fixture that uses `yield` follows the same setup-then-cleanup shape.

### Common mistakes

- Leaving out `try`/`finally` in the generator version, so cleanup is skipped when the block raises.
- Returning True from `__exit__` by accident, which silently hides errors.
- Using the resource after the block has ended, when it is already closed.
