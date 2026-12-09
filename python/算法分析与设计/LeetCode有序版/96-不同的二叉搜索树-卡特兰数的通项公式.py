#这题需要进行数学上的考量，通过不完全归纳法来猜测和估计dp公式
from functools import cache
@cache
def dfs(nums):
    ans=0
    if nums<=1:
        return 1
    else:
        for j in range(nums):
            ans+=dfs(j)*dfs(nums-1-j)
        return ans
print(dfs(19))
import math
def catalan_formula(n):
    return math.comb(2*n,n)//(n+1)
print(catalan_formula(19))