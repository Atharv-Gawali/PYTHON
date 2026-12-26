def check_even(no):
    return (no %2 == 0)

def increment(no):
    return (no+1)

def addition(a,b):
    return (a+b)

def filterX(task, elemets):
    result = []

    for no in elemets:
        ret = task(no)

        if ret == True:
            result.append(no)

    return result

def mapX(task, elements):
    result =[]

    for no in elements:
        ret = task(no)
        result.append(ret)

    return result

#[3,5,7,9]
def reduceX(task, elements):
    
    ret = 0
    for no in elements:
        ret = task(ret,no)

    return ret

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