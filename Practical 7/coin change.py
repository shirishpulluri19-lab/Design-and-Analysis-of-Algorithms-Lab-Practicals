def coin_change(n, coins):
    m = len(coins)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = 1

    for i in range(1, m + 1):
        for j in range(1, n + 1):
           if j < coins[i - 1]:
              dp[i][j] = dp[i - 1][j]
           else:
               dp[i][j] = dp[i - 1][j] + dp[i][j - coins[i - 1]]
    return dp[m][n]

n = int(input("Enter target amount: "))


coins = list(map(int, input("coin values ").split()))

print("Number of ways:", coin_change(n, coins))
