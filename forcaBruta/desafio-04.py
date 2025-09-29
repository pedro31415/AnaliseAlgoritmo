def distinctPares(pares_number):
    result = set()

    for i in range(len(pares_number)):
        for j in range(i + 1, len(pares_number)):
            if(pares_number[i] !=  pares_number[j]):
                par = tuple(sorted([pares_number[i], pares_number[j]]))
                result.add(par)

    return result

if __name__ == "__main__":
    pares_number = [1,4,5,1]

    result = distinctPares(pares_number)
    print(result)
