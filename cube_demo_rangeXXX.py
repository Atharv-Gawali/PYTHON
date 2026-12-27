import os
import time

def sum_cube(no):
    sum = 0 

    print("PID is:", os.getpid())
    for i in range(1,no +1,1):
        sum = sum + i**3

    return sum

def main():

    start_time = time.perf_counter()

    data = [10000000,20000000,30000000,40000000]
    result = []
    
    for no in data:
        ret = sum_cube(no)
        result.append(ret)

    print(result)

    end_time = time.perf_counter()
    print(f"required time is{end_time - start_time}:.4f")

if __name__ == "__main__":
    main()