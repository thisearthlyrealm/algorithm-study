from functools import cache
n=int(input())        #常规的动态规划
def climb(n):
    if n==1:
        return 1
    if n==2:
        return 2
    a=1
    b=2
    for _ in range(1,n):
        a,b=b,a+b
    return a
print(climb(n))
"""     #自动的记忆化搜索
@cache
def climb(n):
    if n==1:
        return 1
    if n==2:
        return 2
    return climb(n-1)+climb(n-2)
print(climb(n))
"""
"""      #手动的记忆化搜索
def climb(n,dp=None):
    if dp is None:
        dp={}
    if n in dp:
        return dp[n]
    if n<=0:
        return n
    dp[n]=climb(n-1,dp)+climb(n-2,dp)
    return dp[n]
"""
