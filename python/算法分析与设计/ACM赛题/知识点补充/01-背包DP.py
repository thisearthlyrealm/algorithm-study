def zero_one_knapsack_2d():
    n, C = map(int, input().split())
    w = [0]  # w[0]占位，无意义
    v = [0]
    for _ in range(n):
        wi, vi = map(int, input().split())
        w.append(wi)
        v.append(vi)
    dp = [[0] * (C + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, C + 1):
            if j < w[i]:
                dp[i][j] = dp[i - 1][j]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i - 1][j - w[i]] + v[i])
    return dp[n][C]
print("二维数组版最大价值：", zero_one_knapsack_2d())
def zero_one_knapsack_1d():
    n, C = map(int, input().split())
    w = []
    v = []
    for _ in range(n):
        wi, vi = map(int, input().split())
        w.append(wi)
        v.append(vi)
    dp = [0] * (C + 1)
    for i in range(n):
        for j in range(C, w[i] - 1, -1):
            dp[j] = max(dp[j], dp[j - w[i]] + v[i])
    return dp[C]
print("一维数组版最大价值：", zero_one_knapsack_1d())