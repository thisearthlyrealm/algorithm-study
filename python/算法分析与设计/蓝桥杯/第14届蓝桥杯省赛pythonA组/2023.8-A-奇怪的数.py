MOD = 998244353
def main():
    import sys
    from functools import lru_cache
    n, m = map(int, sys.stdin.readline().split())
    # 数位DP核心函数（记忆化搜索）
    @lru_cache(maxsize=None)
    def dp(pos, pre1, pre2, pre3, pre4, is_limit):
        if pos == n:
            return 1  # 处理完所有位，合法计数+1
        res = 0
        current_pos = pos + 1  # 实际数位（从1开始）
        if current_pos % 2 == 1:
            digits = [1, 3, 5, 7, 9]
        else:
            digits = [0, 2, 4, 6, 8]
        for d in digits:
            if pos >= 4:
                total = pre1 + pre2 + pre3 + pre4 + d
                if total > m:
                    continue  # 超过m，跳过
            new_pre1 = pre2
            new_pre2 = pre3
            new_pre3 = pre4
            new_pre4 = d
            res += dp(pos + 1, new_pre1, new_pre2, new_pre3, new_pre4, False)
            res %= MOD
        return res % MOD
    ans = dp(0, 0, 0, 0, 0, False)
    print(ans % MOD)
    dp.cache_clear()
if __name__ == "__main__":
    main()