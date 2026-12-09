grid=[['1','1','1','1','0'],
      ['1','1','0','1','0'],
      ['1','1','0','0','0'],
      ['0','0','0','0','0']]
m=len(grid)
n=len(grid[0])
def dfs(grid,i,j):
    if i<0 or i>=m or j<0 or j>=n or grid[i][j]!='1':
        return
    grid[i][j]='2'
    dfs(grid,i-1,j)
    dfs(grid,i+1,j)
    dfs(grid,i,j-1)
    dfs(grid,i,j+1)
ans=0
for i,row in enumerate(grid):
    for j,col in enumerate(row):
        if col=='1':
            dfs(grid,i,j)
            ans+=1
print(ans)



