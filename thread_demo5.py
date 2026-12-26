def sum_even(no):
    sum = 0

    for i in range(2,no,2):
        sum = sum + i

    print("sum of even elemets:",sum)

def sum_odd(no):
    sum = 0

    for i in range(1,no,2):
        sum = sum + i

    print("sum of odd elemets:",sum)

def main():
    sum_even(900000000)
    sum_odd(900000000)

if __name__ == "__main__":
    main()