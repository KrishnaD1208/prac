def knapsack(values, weights, W):
    dp = [0] * (W + 1)
    for i, wt in enumerate(weights):
        val = values[i]
        for c in range(W, wt - 1, -1):
            if dp[c - wt] + val > dp[c]:
                dp[c] = dp[c - wt] + val
    return dp[W]

if __name__ == "__main__":
    vals = [60, 100, 120]
    wts  = [10, 20, 30]
    cap  = 50
    print(knapsack(vals, wts, cap))
