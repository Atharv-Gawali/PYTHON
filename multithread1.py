#serial processing

def add(a,b):
    ans = a+b
    print("addition is:",ans)

def sub(a,b):
    ans = a-b
    print("subtraction is:",ans)

def  main():
    print("main thread started.")

    add(11,10)
    sub(11,10)

    print("main thread terminated.")

if __name__ == "__main__":
    main()