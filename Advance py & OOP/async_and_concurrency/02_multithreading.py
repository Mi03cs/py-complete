import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def greet(name):
    print("Hello from", name, threading.current_thread().name)

thread = threading.Thread(target=greet, args=("Ali",))
thread.start()
thread.join()
print("Main thread finished")

"""
Case 1 - Easy:
A Thread runs a function in a separate path of execution.
start() begins the thread, and join() waits for it to finish.
current_thread().name shows which thread printed the message.
The main thread continues only after the worker is done.
"""

results = []

def add_order(order_id):
    time.sleep(0.01)
    results.append(order_id)

threads = []
for order_id in [1, 2, 3, 4]:
    thread = threading.Thread(target=add_order, args=(order_id,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Results:", results)

"""
Case 2 - Medium:
Four threads each add one order id to a shared list.
sleep stands in for a small amount of work.
Waiting for every thread makes sure all results are present.
Threads can finish in any order, so the list order may vary.
"""

counter = 0
lock = threading.Lock()

def increment():
    global counter
    for _ in range(5000):
        with lock:
            counter += 1

threads = [threading.Thread(target=increment) for _ in range(4)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print("Counter:", counter)

"""
Case 3 - Advanced:
Two threads changing the same number can lose updates.
The lock allows only one thread inside the protected block.
with lock also releases the lock when the block ends.
The final counter is 20000, which means no update was lost.
"""

from queue import Queue

def worker(queue, name):
    while True:
        task = queue.get()
        if task is None:
            break
        print(name, "handled", task)
        queue.task_done()

queue = Queue()
for task in ["email", "report", "cleanup"]:
    queue.put(task)
queue.put(None)

thread = threading.Thread(target=worker, args=(queue, "worker-1"))
thread.start()
thread.join()
print("Queue empty?", queue.empty())

"""
Case 4 - Extra:
The queue holds tasks and the worker pulls them one by one.
None is used as a stop signal for the worker.
task_done() tells the queue that one item was completed.
This keeps producers and workers separate.
"""

def process(order_id):
    time.sleep(0.01)
    return order_id * 2

with ThreadPoolExecutor(max_workers=3) as pool:
    futures = [pool.submit(process, order_id) for order_id in [1, 2, 3, 4]]
    for future in as_completed(futures):
        print("Got:", future.result())

"""
Case 5 - Industrial:
ThreadPoolExecutor manages a group of worker threads for us.
submit() sends a job and returns a future object.
as_completed() yields each future as soon as it finishes.
Results may print out of order, which is normal in concurrent work.
"""
