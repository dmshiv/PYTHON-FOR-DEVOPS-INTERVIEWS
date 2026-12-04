from threading import Thread

# Import Lock
# Lock prevents multiple threads from modifying
# shared resource simultaneously
from threading import Lock


counter = 0

# Create lock object
lock = Lock()

def increment():

    global counter

    for _ in range(100000):

        # Acquire lock before modifying shared variable
        #
        # Only ONE thread can enter this block at a time
        with lock:
            counter += 1


t1 = Thread(target=increment)
# OUTPUT: Thread 1 created (not started yet)
# t1 = <Thread(Thread-1, initial)>


t2 = Thread(target=increment)
# OUTPUT: Thread 2 created (not started yet)
# t2 = <Thread(Thread-2, initial)>


t1.start()
# OUTPUT: Thread 1 begins execution
# Terminal: (no output yet, just running in background)
# ⏱️ Time: 0ms - Thread 1 starts incrementing counter


t2.start()
# OUTPUT: Thread 2 begins execution
# Terminal: (no output yet, just running in background)
# ⏱️ Time: 0-5ms - Thread 2 ALSO starts incrementing counter
# NOW BOTH THREADS RUN SIMULTANEOUSLY → PROTECTED BY LOCK!


t1.join()
# OUTPUT: Main thread WAITS for Thread 1 to finish
# Terminal: (waiting... waiting... waiting...)
# ⏱️ Approximately 0.5-1 second (depends on CPU)


t2.join()
# OUTPUT: Main thread WAITS for Thread 2 to finish
# Terminal: (waiting... waiting... waiting...)


print(counter)
# OUTPUT: Always prints 200000 (100k from thread1 + 100k from thread2)
# ✅ CORRECT because of Lock protection!

##Q's

# VERY IMPORTANT interview concepts
# 1. What is race condition?

# When:

# multiple threads access shared data
# timing/order affects result

# Causes:

# inconsistent data
# corrupted state
# hard-to-debug production bugs
# 2. What is shared resource?

# Here:

# counter

# Both threads modify same memory.

# That’s shared state.

# 3. What does Lock do?
# lock = Lock()

# Ensures:

# only one thread enters critical section

# Prevents concurrent modification.

# 4. Why with lock:?

# Automatically:

# acquires lock
# releases lock safely

# Cleaner than:

# lock.acquire()
# lock.release()
# 5. Why dangerous in production?

# Race conditions can cause:

# incorrect billing
# corrupted DB writes
# duplicate requests
# broken counters
# random failures

# VERY real-world issue.

# EXTREMELY LIKELY follow-up

# “Can locks create problems?”

# YES.

# Possible:

# deadlocks
# contention
# performance slowdown


