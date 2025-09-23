def fib(n): 
    if(n <= 1):
        return n
    
    return fib(n - 1) + fib(n - 2)
    

if __name__  == '__main__':
    numbers_fibonacci = 40
    value_fibonacci = fib(numbers_fibonacci)

    print(value_fibonacci)
