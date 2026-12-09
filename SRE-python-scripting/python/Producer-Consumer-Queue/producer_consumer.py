# Import Thread class
from threading import Thread

# Import Queue
# Queue safely shares data between threads
from queue import Queue

# Import time module
import time


# Create queue object
#
# Producer adds tasks here
# Consumer removes tasks from here
task_queue = Queue()


# Producer function
#
# Simulates generating tasks/jobs
def producer():

    # Generate 5 tasks
    for i in range(5):

        # Create task name
        task = f"task-{i}"

        # Add task into queue
        #
        # Queue handles synchronization internally
        task_queue.put(task)

        print(f"Produced: {task}")

        # Simulate delay
        time.sleep(1)


# Consumer function
#
# Simulates processing tasks/jobs
def consumer():

    # Process 5 tasks
    for _ in range(5):

        # Get task from queue
        #
        # Automatically waits if queue empty
        task = task_queue.get()

        print(f"Consumed: {task}")

        # Mark task as completed
        task_queue.task_done()

        # Simulate processing time
        time.sleep(2)


# Create producer thread
producer_thread = Thread(target=producer)

# Create consumer thread
consumer_thread = Thread(target=consumer)


# Start threads
producer_thread.start()
consumer_thread.start()


# Wait for threads to finish
producer_thread.join()
consumer_thread.join()


print("\nAll tasks processed.")