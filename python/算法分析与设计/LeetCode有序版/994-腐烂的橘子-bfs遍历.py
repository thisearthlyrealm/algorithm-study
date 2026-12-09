import collections
grid=[[2,1,1],[1,1,0],[0,1,1]]
def bfs(grid):
    m=len(grid)
    n=len(grid[0])
    directions=[(1,0),(0,1),(-1,0),(0,-1)]
    queue=collections.deque()
    max_time=0
    for i,row in enumerate(grid):
        for j,col in enumerate(row):
            if col==2:
                queue.append((i,j,0))
    while queue:
        i,j,time=queue.popleft()
        max_time=max(max_time,time)
        for di,dj in directions:
            ni=i+di
            nj=j+dj
            if 0<=ni<m and 0<=nj<n and grid[ni][nj]==1:
                grid[ni][nj]=2
                queue.append((ni,nj,time+1))
    return max_time
time=bfs(grid)
for row in grid:
    if 1 in row:
        print(-1)
        exit()
print(time)
