def duplicateNumber(value_number):

    for i in range(len(value_number)):
        for j in range(i + 1, len(value_number)):
            if(value_number[i] == value_number[j]):
                return value_number[i]
    return -1

if __name__ == "__main__":
    value_number = [0, 4, 6, 32, 3, 1, 10, 10, 12, 4]

    result = duplicateNumber(value_number)

    if(result != -1):
        print(result)
    else:
        print("Não há valores duplicados")

