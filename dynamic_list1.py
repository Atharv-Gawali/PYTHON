def main():
    data = []

    size = int(input("enter no of elememts:"))

    print("please enter elements")
    for i in range((size)):
        no = int(input())
        data.append(no)

    print("user entered data:", data)

if __name__ == "__main__":
    main()