from marvellous_tools import*

check_even = lambda no : no%2 == 0

increment = lambda no :(no+1)

addition = lambda a,b: (a+b)

def main():
    data = [1,2,3,4,5,6,7,8,9]

    print("input data", data)

    fdata = list(filterX(check_even, data)) #[2,4,6,8]
    print("data after filter:", fdata)

    mdata = list(mapX(increment, fdata)) #[3,5,7,9]
    print("data after map:", mdata)

    rdata = reduceX(addition,mdata)
    print("data after reduce:",rdata)


if __name__ == "__main__":
    main()