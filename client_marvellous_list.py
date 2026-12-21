import marvellous_list

def main():
    data = []

    size = int(input("enter no of elememts:"))

    print("please enter elements")
    for i in range((size)):
        no = int(input())
        data.append(no)

    
    ans = marvellous_list.summation(data)
    print("summation is:",ans)

if __name__ == "__main__":
    main()