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