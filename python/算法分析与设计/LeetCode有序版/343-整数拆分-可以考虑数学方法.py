n=int(input())
def int_split_math(n):#这是纯数学解法
    if n<2:
        return 0
    if n==2 :
        return 1
    elif n==3:
        return 2
    elif n==4:
        return 4
    else:
        a=n%3
        if a==0:
            return 3**(n//3)
        elif a==1:
            return 3**((n-4)//3)*4
        elif a==2:
            return 3**((n-2)//3)*2
print(int_split_math(n))
def int_split_dp(n):#动态规划的方法，不断进行拆分，有点像带手动缓存的dp
    dp=[0]*(n+1)
    dp[2]=1
    for i in range(3,n+1):
        for j in range(1,i):
            dp[i]=max(dp[i],j*(i-j),j*dp[i-j])
    return dp[n]
print(int_split_dp(n))