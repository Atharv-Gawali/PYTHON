def sum_cube(no):
    sum = 0 
    for i in range(1,no +1,1):
        sum = sum + i**3

    return sum

print(sum_cube(50000000))