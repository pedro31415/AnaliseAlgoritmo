def numero_de_caminhos(m, n):
    dp = [[0] * n for _ in range(m)]

    for i in range(m):
        dp[i][0] = 1
    for j in range(n):
        dp[0][j] = 1
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
    
    return dp[m - 1][n - 1]

print(f"Para uma grade 3x2: {numero_de_caminhos(3, 2)} caminhos") # Saída: 3
print(f"Para uma grade 7x3: {numero_de_caminhos(7, 3)} caminhos") # Saída: 28