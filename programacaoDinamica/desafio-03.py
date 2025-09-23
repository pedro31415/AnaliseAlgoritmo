def soma_subconjunto(nums, target):
    n = len(nums)
    
    dp = [[False] * (target + 1) for _ in range(n + 1)]
    
    for i in range(n + 1):
        dp[i][0] = True
        
    for i in range(1, n + 1):
        for j in range(1, target + 1):
            if dp[i - 1][j]:
                dp[i][j] = True
            elif j >= nums[i - 1]:
                dp[i][j] = dp[i - 1][j - nums[i - 1]]
                
    return dp[n][target]

conjunto1 = [3, 34, 4, 12, 5, 2]
alvo1 = 9
print(f"Conjunto: {conjunto1}, Alvo: {alvo1} -> Subconjunto com soma {alvo1} existe? {soma_subconjunto(conjunto1, alvo1)}") # Saída: True

conjunto2 = [3, 34, 4, 12, 5, 2]
alvo2 = 30
print(f"Conjunto: {conjunto2}, Alvo: {alvo2} -> Subconjunto com soma {alvo2} existe? {soma_subconjunto(conjunto2, alvo2)}") # Saída: False