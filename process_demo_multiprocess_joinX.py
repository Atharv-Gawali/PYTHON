import multiprocessing
import os

def sum_even():

    print("sum even process started with PID:", os.getpid())
    print("PID of parent of sum even is:", os.getppid())

def sum_odd():

    print("sum odd process started with PID:", os.getpid())
    print("PID of parent of sum odd is:", os.getppid())

def main():

    print("main process started with PID", os.getpid())
    print("PID of parent process of main process is:", os.getppid())

    t1 = multiprocessing.Process(target=sum_even)
    t2 = multiprocessing.Process(target=sum_odd)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("main process terminated")

if __name__ == "__main__":
    main()