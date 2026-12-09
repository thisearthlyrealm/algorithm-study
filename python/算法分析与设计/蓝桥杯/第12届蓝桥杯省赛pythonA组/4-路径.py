def gcd(a,b):
    if b==0:
        return a
    return gcd(b,a%b)
def gbs(a,b):
    return a*b//(gcd(a,b))
dp=[float('inf')]*2022
dp[1]=0
for i in range(1,2022):
    for j in range(i+1,i+22):
        if j>=2022:
            break
        dp[j]=min(dp[j],dp[i]+gbs(i,j))
print(dp[2021])