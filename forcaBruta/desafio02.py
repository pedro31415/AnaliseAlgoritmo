def palindrome(text_value):
    reversed_value =  [""] * len(text_value)

    for i in range(len(text_value)):
        reversed_value[len(text_value) -  1  - i] = text_value[i]
    
    reversed_value = "".join(reversed_value)
    print(reversed_value)
    print(text_value)
    if (reversed_value == text_value):
        return 1
    
    return -1

if __name__ == "__main__":
    text_value = "anilina"

    result = palindrome(text_value)

    if (result == 1):
        print("É palindromo")
    else:
        print("Não é palindromo")
