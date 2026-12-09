def solution_1(grid):
    n=len(grid)
    m=len(grid[0])
    inf=float('inf')
    dp=[[inf]*(m+1) for _ in range(n+1)]
    dp[1][1]=grid[0][0]
    for i in range(1,n+1):
        for j in range(1,m+1):
            if i==1 and j==1:
                continue
            dp[i][j]=min(dp[i-1][j],dp[i][j-1])+grid[i-1][j-1]
    return dp[n][m]
def main():
    grid=[[1,3,1],[1,5,1],[4,2,1]]
    ans=solution_1(grid)
    print(ans)
if __name__=="__main__":
    main()