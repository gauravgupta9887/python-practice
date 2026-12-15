# Online Python compiler (interpreter)
# Write and run Python online using this editor.

# Exercise 1: Countdown with next()
# Write a generator countdown(n) that yields numbers from n down to 1, then prints "Liftoff!" when exhausted.

def countdown(n):
    while n>0:
        yield n
        n -= 1
    print("Liftoff!")

num = int(9)
gen = countdown(num)

for i in range(num):
    print(next(gen))


print("--------------------------------")
# Create a generator fib() that yields Fibonacci numbers indefinitely (0, 1, 1, 2, 3, 5...). Use a for loop with a break (or itertools.islice) to print the first 8 numbers.

def feb():
  a,b = 0, 1
  while True:
    yield a
    a,b = b, a+b

gen = feb()

for i in range(8):
    print(next(gen))
    
  