def problema_escada(n):
    if n <= 1:
        return 1

    dp = [0] * (n + 1)
    
    dp[0] = 1
    dp[1] = 1

    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]


print(f"Para 2 degraus: {problema_escada(2)} maneiras")  
print(f"Para 3 degraus: {problema_escada(3)} maneiras")  
print(f"Para 4 degraus: {problema_escada(4)} maneiras")
print(f"Para 4 degraus: {problema_escada(5)} maneiras") 
print(f"Para 4 degraus: {problema_escada(7)} maneiras")   