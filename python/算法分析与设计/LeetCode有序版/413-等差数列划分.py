nums=[1,2,3,4]
def Arithmetic_Slices(s):
    ans=0
    n=len(s)
    if n<=2:
        return 0
    d=s[1]-s[0]
    t=0
    for i in range(2,n):
        if s[i]-s[i-1]==d:
            t+=1
        else:
            d=s[i]-s[i-1]
            t=0
        ans+=t
    return ans
print(Arithmetic_Slices(nums))
def Arithmetic_Slices_dp(s):
    n=len(s)
    if n<=2:
        return 0
    dp=[0]*n
    for i in range(2,n):
        if s[i]-s[i-1]==s[i-1]-s[i-2]:
            dp[i]=dp[i-1]+1
    return sum(dp)
print(Arithmetic_Slices_dp(nums))