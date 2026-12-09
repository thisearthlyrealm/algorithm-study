def jiecheng(n):
    i=1
    t=1
    while i<=n:
        t*=i
        i+=1
    return t
n=int(input("请输入："))
m=list(map(int,input("请输入：").split()))
a=max(m)
x=0
for i in m:
    x+=jiecheng(i)
t=a+1
while t>=0:
    if x%(jiecheng(t))==0:
        print(t)
        break
    t-=1
import sys
from math import isqrt
from collections import defaultdict
def count_prime_factor_in_factorial(x, prime):
    """计算x!中质数prime的指数（勒让德公式）"""
    cnt = 0
    while x > 0:
        x = x // prime
        cnt += x
    return cnt
def get_prime_factors_of_sum(s):
    """对数值s做质因数分解，返回{质数: 指数}"""
    factors = defaultdict(int)
    if s == 0:
        return factors
    # 分解2
    while s % 2 == 0:
        factors[2] += 1
        s = s // 2
    # 分解奇数
    for i in range(3, isqrt(s) + 1, 2):
        while s % i == 0:
            factors[i] += 1
            s = s // i
    # 剩余的大质数
    if s > 1:
        factors[s] += 1
    return factors
def main():
    # 读取输入
    n = int(sys.stdin.readline())
    A = list(map(int, sys.stdin.readline().split()))

    # 步骤1：计算所有A_i!的和S
    # 先预处理阶乘（避免重复计算）
    max_A = max(A) if A else 0
    fact = [1] * (max_A + 1)
    for i in range(1, max_A + 1):
        fact[i] = fact[i - 1] * i
    S = sum(fact[a] for a in A)
    if S == 0:
        print(0)
        return
    # 步骤2：对S做质因数分解
    s_factors = get_prime_factors_of_sum(S)
    # 步骤3：枚举最大的m（从可能的最大值向下找）
    # 最大可能的m不超过 max_A + 1（数学推导：阶乘和的最大因数阶乘不会远超max(A_i)）
    max_candidate = max_A + 2
    ans = 0
    for m in range(max_candidate, 0, -1):
        # 检查m!的所有质因数指数是否≤S的指数
        valid = True
        # 遍历m!的所有质因数（只需遍历≤m的质数）
        for prime in s_factors.keys():
            if prime > m:
                continue  # m!中该质数指数为0，无需检查
            # 计算m!中prime的指数
            cnt_m = count_prime_factor_in_factorial(m, prime)
            cnt_s = s_factors[prime]
            if cnt_m > cnt_s:
                valid = False
                break
        # 额外检查m!中是否有S没有的质因数（此时S中该质数指数为0，m!中>0则不合法）
        # 遍历≤m的所有质数，检查是否在s_factors中
        # 先筛出≤m的质数（埃氏筛）
        if m >= 2:
            is_prime = [True] * (m + 1)
            is_prime[0] = is_prime[1] = False
            for i in range(2, isqrt(m) + 1):
                if is_prime[i]:
                    is_prime[i * i: m + 1: i] = [False] * len(is_prime[i * i: m + 1: i])
            primes = [p for p in range(2, m + 1) if is_prime[p]]
            for p in primes:
                if p not in s_factors and count_prime_factor_in_factorial(m, p) > 0:
                    valid = False
                    break
        if valid:
            ans = m
            break
    print(ans)
if __name__ == "__main__":
    main()