import math
n=21
state=1<<22
Map=[[0]*(n+2) for _ in range(n+2)]
dp=[[0]*(n+2) for _ in range(state)]
dp[1<<1][1]=1
for i in range(1,n+1):
    for j in range(1,n+1):
        if math.gcd(i,j)==1:
            Map[i][j]=1
for i in range(state):
    for j in range(1,n+1):
        if i>>j&1:
            for k in range(1,n+1):
                if Map[k][j]==1 and i>>k&1:
                    dp[i][j]+=dp[i-(1<<k)][k]
ans = 0
for k in range(2, n + 1):
    if Map[k][1]:
        ans += dp[1<<22-1][k]
print(ans)
