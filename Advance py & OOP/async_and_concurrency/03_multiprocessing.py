import multiprocessing
import os
import time
from concurrent.futures import ProcessPoolExecutor

def square_number(n):
    return n * n

def add_one(n):
    return n + 1

def queue_worker(queue, name):
    queue.put((name, os.getpid()))

def show_process(name):
    print(name, "runs in pid", os.getpid())

def add_to_shared(shared, lock):
    with lock:
        shared.value += 1

if __name__ == "__main__":
    process = multiprocessing.Process(target=show_process, args=("worker",))
    process.start()
    process.join()
    print("Parent pid", os.getpid())

"""
Case 1 - Easy:
Process starts a separate Python process with its own memory.
The main guard is needed on Windows so child processes do not restart the file.
start() launches the child, and join() waits for it.
The parent and child print different process ids.
"""

if __name__ == "__main__":
    with multiprocessing.Pool(processes=2) as pool:
        results = pool.map(square_number, [2, 3, 4, 5])
    print("Squares:", results)

"""
Case 2 - Medium:
Pool manages several worker processes.
map() sends each number to a worker and collects results in order.
square_number is defined at the top level so child processes can find it.
The main guard keeps the pool safe when Python spawns new processes.
"""

if __name__ == "__main__":
    queue = multiprocessing.Queue()
    for name in ["alpha", "beta"]:
        process = multiprocessing.Process(target=queue_worker, args=(queue, name))
        process.start()

    messages = [queue.get() for _ in range(2)]
    print("Messages:", messages)

"""
Case 3 - Advanced:
A Queue passes data between processes safely.
Each child sends its name and process id back to the parent.
The parent reads two messages, one from each child.
This is useful when workers must return results as they finish.
"""

if __name__ == "__main__":
    shared = multiprocessing.Value("i", 0)
    lock = multiprocessing.Lock()
    processes = [multiprocessing.Process(target=add_to_shared, args=(shared, lock)) for _ in range(4)]

    for process in processes:
        process.start()
    for process in processes:
        process.join()

    print("Shared value:", shared.value)

"""
Case 4 - Extra:
Value gives processes a shared number in shared memory.
The lock protects it so two processes do not update at once.
Four processes each add one, so the final value is four.
This shows how to share small state without a queue.
"""

if __name__ == "__main__":
    numbers = [10, 20, 30, 40]
    with ProcessPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(add_one, numbers))
    print("Updated:", results)
    print("Workers used:", min(2, len(numbers)))

"""
Case 5 - Industrial:
ProcessPoolExecutor is the higher-level way to run functions in processes.
It distributes the numbers and returns results in input order.
The main guard protects Windows users from spawn errors.
Processes are a good choice for heavy CPU work that needs separate memory.
"""
