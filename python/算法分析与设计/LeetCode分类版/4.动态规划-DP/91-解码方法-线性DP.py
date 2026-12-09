def code(n):
    if 0<=n<=26:
        return chr(64+n)
    else:
        return 0
s="27"
def num_dp(s):
    n=len(s)
    if n==0 or int(s[0])==0:
        return 0
    dp=[0]*n
    dp[0]=1
    dp[1]=1
    for i in range(1,n):
        if 1<=int(s[i])<=9:
            dp[i]+=dp[i-1]
        if 10<=int(s[i-1]+s[i])<=26:
            if i>=2:
                dp[i]+=dp[i-2]
            if i==1:
                dp[i]+=1
    return dp[-1]
print(num_dp(s))
