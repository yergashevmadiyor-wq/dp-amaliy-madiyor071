def eng_kam_tanga(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for i in range(coin, amount + 1):
            dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1

# Misollar
print(eng_kam_tanga([1, 5, 6, 9], 11))   # 2  (5+6)
print(eng_kam_tanga([1, 3, 4], 6))       # 2  (3+3 yoki 1+1+4)
