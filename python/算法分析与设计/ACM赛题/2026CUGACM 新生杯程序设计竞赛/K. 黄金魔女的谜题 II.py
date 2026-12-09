import sys
MOD=10**9+7
def solution(n,k,g):
    if k==0:
        return 1
    dp=[[[0]*(g+2) for _ in range(k+2)]for _ in range(n+2)]
    dp[0][0][0]=1
    for i in range(n):
        for j in range(k+1):
            for c in range(g+1):
                if dp[i][j][c]==0:
                    continue
                dp[i+1][j][c]=(dp[i+1][j][c]+dp[i][j][c])%MOD
                nj=j+1
                if nj>k:
                    continue
                if j==0:
                    nc=1
                else:
                    nc=c
                if nc<=g:
                    dp[i+1][nj][nc]=(dp[i+1][nj][nc]+dp[i][j][c])%MOD
    res=0
    for c in range(1,g+1):
        res=(res+dp[n-1][k-1][c])%MOD
    if g==1:
        res=n*k%MOD if k>0 else 1
    else:
        res=res*n%MOD
    return res%100
def main():
    n,k,g=map(int,input().split())
    print(solution(n,k,g))
if __name__=="__main__":
    main()