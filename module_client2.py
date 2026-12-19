import arithmetic as ar

def main():
    value1 =int(input("enter first num"))
    value2 =int(input("enter second num"))

    ans = ar.addition(value1, value2)
    print("Addition is:", ans)

    ans = ar.substraction(value1, value2)
    print("subtraction is:", ans)

if __name__ == "__main__":
    main()