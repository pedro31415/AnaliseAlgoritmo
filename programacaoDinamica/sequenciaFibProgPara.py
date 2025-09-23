def fib_top_down(n, memo):
    if memo[n] != -1:
        return memo[n]
    
    memo[n] = fib_top_down(n - 1, memo) + fib_top_down(n -2, memo)
    return memo[n]



if __name__ == '__main__': 
    position = 40

    memo = [-1] * (position + 1) 
    memo[0] = 0
    memo[1] = 1

    value_position = fib_top_down(position, memo)
    print(value_position)

     

