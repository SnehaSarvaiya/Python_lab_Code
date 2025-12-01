import threading

def print_even(n, condition, state):
    for _ in range(n // 2 + 1):        # number of even numbers from 0..n
        with condition:
            while state["turn"] != "even":
                condition.wait()
            print(state["num"])        # even number
            state["num"] += 1
            state["turn"] = "odd"
            condition.notify()

def print_odd(n, condition, state):
    for _ in range((n + 1) // 2):      # number of odd numbers from 0..n
        with condition:
            while state["turn"] != "odd":
                condition.wait()
            print(state["num"])        # odd number
            state["num"] += 1
            state["turn"] = "even"
            condition.notify()

if __name__ == "__main__":
    n = int(input("Enter n: "))

    condition = threading.Condition()
    state = {"num": 0, "turn": "even"}   # start from 0 (even)

    t_even = threading.Thread(target=print_even, args=(n, condition, state))
    t_odd = threading.Thread(target=print_odd, args=(n, condition, state))

    t_even.start()
    t_odd.start()

    t_even.join()
    t_odd.join()
