from functools import reduce

def checkeven(no):
    return (no%2 == 0)

def increment(no):
    return no +1 

def addition(a,b):
    return a+ b

def main():
    data = [1,2,3,4,5,6]

    print("input data", data)

    fdata = list(filter(checkeven, data))
    print("data after filter", fdata)

    mdata = list(map(increment, fdata))
    print("data after map", mdata)

    rdata = reduce(addition, mdata)
    print("data after reduce", rdata)

if __name__ == "__main__":
    main()