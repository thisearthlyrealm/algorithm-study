"""
y^val=x
y=x^val
"""
from functools import cache
MOD=10**9+7
def solutions_1(grid,k):
    m=len(grid)
    n=len(grid[0])
    @cache
    def dfs(i,j,x):
        if i<0 or i>=m or j<0 or j>=n:
            return 0
        val=grid[i][j]
        if i==0 and j==0:
            return 1 if x==val else 0  #深度遍历必须压有一个赋值操作
        return (dfs(i-1,j,x^val)+dfs(i,j-1,x^val))%MOD
    return dfs(m-1,n-1,k)
def solutions_2(grid,k):
    m=len(grid)
    n=len(grid[0])
    max_num=max(map(max,grid))
    u=1<<max_num.bit_length()
    if k>=u:
        return 0
    dp=[[[0]*u for _ in range(n+1)]for _ in range(m+1)]
    dp[0][1][0]=1
    for i,row in enumerate(grid):
        for j,val in enumerate(row):
            for x in range(u):
                dp[i+1][j+1][x]=(dp[i][j+1][x^val]+dp[i+1][j][x^val])%MOD
    return dp[m][n][k]
def main():
    grid=[[1,3,3,3],[0,3,3,2],[3,0,1,1]]
    k=2
    ans1=solutions_1(grid,k)
    ans2=solutions_2(grid,k)
    print(ans1)
    print(ans2)
if __name__=="__main__":
    main()