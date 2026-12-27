import time

import threading
import multiprocessing

def sum_even(no):
    sum = 0

    print("sum even thread started...")
    for i in range(2,no,2):
        sum = sum + i

    print("sum of even elemets:",sum)


def sum_odd(no):
    sum = 0

    print("sum odd thread started...")
    
    for i in range(1,no,2):
        sum = sum + i

    print("sum of odd elemets:",sum)

def main():

    print("main thread started")

    start_time = time.perf_counter()

    t1 = multiprocessing.Process(target=sum_even, args=(90000000,))
    t2 = multiprocessing.Process(target=sum_odd, args=(90000000,))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    end_time = time.perf_counter()

    print(f"time required:{end_time - start_time:.4f}")

    print("main thread terminated")

if __name__ == "__main__":
    main()