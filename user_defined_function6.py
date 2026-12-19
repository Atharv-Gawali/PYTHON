def addition(no1, no2):
    result = 0
    result = no1 +no2
    return result

def main():
    value1 =int(input("enter first num"))
    value2 =int(input("enter second num"))

    sum = addition(value1, value2)

    print("Addition is:", sum)

if __name__ == "__main__":
    main()