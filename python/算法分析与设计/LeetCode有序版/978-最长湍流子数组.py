arr=[9,4,2,10,7,8,8,1,9]
def LTS(s):
    n=len(s)
    if n<=1:
        return n
    if n==2:
        if s[0]==s[-1]:
            return 1
        else:
            return 2
    dp=[1]*n
    dp[0]=1
    dp[1]=1 if s[0]==s[1] else 2
    for i in range(2,n):
        if (s[i]-s[i-1])*(s[i-1]-s[i-2])<0:
            dp[i]=dp[i-1]+1
        else:
            dp[i]=2 if s[i]!=s[i-1] else 1
    return max(dp)
print(LTS(arr))