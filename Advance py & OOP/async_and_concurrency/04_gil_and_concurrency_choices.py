import multiprocessing
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor

def cpu_task(n):
    total = 0
    for i in range(n):
        total += i
    return total

def add_one(n):
    return n + 1

print("CPU count:", os.cpu_count())
print("Switch interval:", sys.getswitchinterval())
print("Main thread:", threading.current_thread().name)
print("GIL note: threads share one interpreter lock")

"""
Case 1 - Easy:
os.cpu_count() shows how many CPU cores the machine reports.
getswitchinterval() is how often Python may switch between threads.
Threads in one process share the same interpreter and memory.
The Global Interpreter Lock allows only one thread to run Python code at once.
"""

def io_task(name):
    time.sleep(0.05)
    return name

start = time.perf_counter()
for name in ["a", "b", "c"]:
    io_task(name)
serial = time.perf_counter() - start

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=3) as pool:
    list(pool.map(io_task, ["a", "b", "c"]))
threaded = time.perf_counter() - start

print("Serial:", round(serial, 3))
print("Threaded:", round(threaded, 3))
print("Threads helped?", threaded < serial)

"""
Case 2 - Medium:
Each task sleeps, which does not need the Python interpreter.
Threads wait at the same time, so the threaded run is faster.
This is called I/O-bound work.
Threading is a good fit for waits, network calls, and file work.
"""

def run_cpu(count):
    return cpu_task(count)

start = time.perf_counter()
run_cpu(200000)
run_cpu(200000)
serial = time.perf_counter() - start

start = time.perf_counter()
threads = [threading.Thread(target=run_cpu, args=(200000,)) for _ in range(2)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
threaded = time.perf_counter() - start

print("Serial:", round(serial, 3))
print("Threaded:", round(threaded, 3))
print("GIL blocks real parallel Python work?", threaded >= serial * 0.8)

"""
Case 3 - Advanced:
Both versions do the same CPU counting work.
Threads do not make pure Python loops run on two cores.
The GIL keeps one thread executing Python bytecode at a time.
Use processes instead when you need true parallel CPU work.
"""

if __name__ == "__main__":
    start = time.perf_counter()
    with multiprocessing.Pool(processes=2) as pool:
        results = pool.map(cpu_task, [200000, 200000])
    elapsed = time.perf_counter() - start
    print("Process results:", len(results))
    print("Elapsed:", round(elapsed, 3))

"""
Case 4 - Extra:
Each process gets its own interpreter and its own GIL.
Two processes can run Python loops on two CPU cores.
Pool.map sends one number to each worker.
The main guard is required so child processes import the file safely.
"""

def choose_runner(task_type):
    if task_type == "io":
        return "ThreadPoolExecutor"
    if task_type == "cpu":
        return "ProcessPoolExecutor"
    return "single thread"

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=2) as pool:
        values = list(pool.map(add_one, [1, 2, 3]))
    print("I/O result:", values)
    for kind in ["io", "cpu", "simple"]:
        print(kind, "->", choose_runner(kind))

"""
Case 5 - Industrial:
I/O jobs usually use threads because they spend time waiting.
CPU jobs usually use processes because they need real parallel execution.
Simple work is often fastest without any extra workers.
Choosing the right tool avoids complexity and wasted time.
"""
