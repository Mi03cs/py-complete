import asyncio

async def greet(name):
    await asyncio.sleep(0.01)
    return "Hello " + name

message = asyncio.run(greet("Ali"))
print(message)

"""
Case 1 - Easy:
async def creates a coroutine, which is a function that can pause.
await pauses this coroutine while the sleep finishes.
asyncio.run starts the event loop and waits for the result.
The function returns a normal string that we print.
"""

async def fetch(order_id):
    await asyncio.sleep(0.05)
    return "Order " + str(order_id)

async def main():
    first = await fetch(1)
    second = await fetch(2)
    print(first, second)

asyncio.run(main())

"""
Case 2 - Medium:
Here one coroutine awaits two other coroutines one after the other.
Each fetch waits 0.05 seconds before returning an order name.
The total wait is about 0.10 seconds because the calls are sequential.
This is correct when the second call needs the first result.
"""

async def fetch(order_id):
    await asyncio.sleep(0.05)
    return "Order " + str(order_id)

async def main():
    results = await asyncio.gather(fetch(1), fetch(2), fetch(3))
    print("Loaded:", results)

asyncio.run(main())

"""
Case 3 - Advanced:
gather() runs the three coroutines at the same time on one thread.
While one is sleeping, the event loop runs the others.
The total wait stays close to 0.05 seconds, not 0.15 seconds.
gather returns the results in the same order as the calls.
"""

async def work(name, seconds):
    await asyncio.sleep(seconds)
    return name + " done"

async def main():
    task = asyncio.create_task(work("payment", 0.05))
    print("Task started:", task.done())
    result = await task
    print("Result:", result)
    print("Task done:", task.done())

asyncio.run(main())

"""
Case 4 - Extra:
create_task starts a coroutine in the background immediately.
done() is False at first because the task is still sleeping.
Awaiting the task gives us its final result.
The second done() is True because the work has finished.
"""

async def producer(queue):
    for order_id in [1, 2, 3]:
        await queue.put(order_id)
    await queue.put(None)

async def consumer(queue):
    while True:
        order_id = await queue.get()
        if order_id is None:
            break
        print("Processing order", order_id)
        queue.task_done()

async def main():
    queue = asyncio.Queue()
    await asyncio.gather(producer(queue), consumer(queue))

asyncio.run(main())

"""
Case 5 - Industrial:
A queue joins a producer and a consumer without them calling each other.
The producer puts three order ids and then a None stop signal.
The consumer stops when it sees None.
This pattern is common for background jobs and worker pipelines.
"""
