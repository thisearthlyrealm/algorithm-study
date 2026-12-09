from functools import cache
s="bbbab"
@cache
def lps1(i,j): #记忆化搜素方法
    if i>j:
        return 0
    if i==j:
        return 1
    if s[i]==s[j]:
        return lps1(i+1,j-1)+2
    return max(lps1(i+1,j),lps1(i,j-1))
print(lps1(0,len(s)-1))
def lps2(t):#1:1的动态规划
    n=len(t)
    dp=[[0]*n for _ in range(n)]
    for i in range(n-1,-1,-1):
        for j in range(i+1,n):
            dp[i][i]=1
            if s[i]==s[j]:
                dp[i][j]=dp[i+1][j-1]+2
            if s[i]!=s[j]:
                dp[i][j]=max(dp[i+1][j],dp[i][j-1])
    return dp[0][-1]
print(lps2(s))