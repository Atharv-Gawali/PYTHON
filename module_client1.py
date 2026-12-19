import arithmetic

def main():
    value1 =int(input("enter first num"))
    value2 =int(input("enter second num"))

    ans = arithmetic.addition(value1, value2)
    print("Addition is:", ans)

    ans = arithmetic.substraction(value1, value2)
    print("subtraction is:", ans)

if __name__ == "__main__":
    main()