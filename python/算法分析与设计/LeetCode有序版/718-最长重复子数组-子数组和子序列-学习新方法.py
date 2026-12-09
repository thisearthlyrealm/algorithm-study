nums1=[1,2,3,2,1]
nums2=[3,2,1,4,7]
def lcs(s,t):
    m=len(s)
    n=len(t)
    ans=0
    dp=[[0]*(n+1) for _ in range(m+1)]
    for i in range(1,m+1):
        for j in range(1,n+1):
            if s[i-1]==t[j-1]:
                dp[i][j]=dp[i-1][j-1]+1
                ans=max(ans,dp[i][j])
    return dp[m][n]
print(lcs(nums1,nums2))