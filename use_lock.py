import threading
import time

counter = 0
lock = threading.Lock()

def increment_counter(n, thread_name):
    global counter
    for _ in range(n):
        # critical section
        with lock:                 # acquire() + release() automatically
            counter += 1
            # optional: show which thread updated it
            # print(f"{thread_name} -> {counter}")
        # simulate work
        time.sleep(0.001)

if __name__ == "__main__":
    n = 1000        # how many increments per thread
    num_threads = 5

    threads = []

    for i in range(num_threads):
        t = threading.Thread(
            target=increment_counter,
            args=(n, f"Thread-{i+1}")
        )
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("Expected counter value:", n * num_threads)
    print("Final counter value   :", counter)
