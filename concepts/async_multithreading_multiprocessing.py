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