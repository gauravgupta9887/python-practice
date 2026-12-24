import time
from contextlib import contextmanager

@contextmanager
def timer(label):
    start = time.perf_counter()               # setup
    try:
        yield                                 # the with block runs here
    finally:
        took = time.perf_counter() - start    # cleanup
        print(f"{label} took {took:.2f}s")

with timer("load"):
    time.sleep(0.5)

# prints: load took 0.50s
print("==================================================")

@contextmanager
def opened(path):
    f = open(path)        # setup
    try:
        yield f           # f becomes the name after "as"
    finally:
        f.close()         # cleanup

with opened("notes.txt") as f:
    print(f.read())

print("==================================================")

class Timer:
    def __init__(self, label):
        self.label = label
    def __enter__(self):
        self.start = time.perf_counter()      # setup
    def __exit__(self, exc_type, exc, tb):
        print(f"{self.label} took {time.perf_counter() - self.start:.2f}s")   # cleanup

t = Timer()
t.__enter__()                        # what "with" calls at the start
try:
    print("inside the block")
finally:
    t.__exit__(None, None, None)     # what "with" calls at the end
print("==================================================")

from contextlib import contextmanager

@contextmanager
def opened(path, mode="r"):
    f = open(path, mode)     # setup: open the file
    try:
        yield f              # f is what "as f" receives
    finally:
        f.close()            # cleanup: always close it

with opened("notes.txt") as f:
    print(f.read())

print("==================================================")