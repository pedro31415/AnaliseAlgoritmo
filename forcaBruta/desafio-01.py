def pairSum(values, target):
    for i in range(0, len(values)):
        for j in range(i + 1, len(values)):
            result = values[i] + values[j]
            if(result == target):
                return i, j
    return -1 

if __name__ == "__main__":
    values = [10, 30, 2, 3, 4, 1]
    target = 32

    result = pairSum(values, target)

    if(result == -1):
        print("Não há valores encontrado para a soma")
    else:
        print(result)