coins =[1,2,3]
amount = 10

def coin_change(coins , amount):
    dp = [amount+1]*(amount+1)
    dp[0] =0
    for gobhi in range(1,amount+1):
        for coin in coins:
            if gobhi - coin >= 0:
                dp[gobhi] = min(dp[gobhi] , dp[gobhi-coin]+1)
    return dp[amount] if dp[amount] <= amount else -1
print(coin_change(coins,amount))
