from collections import deque
h,w=map(int,input().split())
g=[list(input().strip()) for _ in range(h)]
sx=sy=tx=ty=-1
for i in range(h):
    for j in range(w):
        if g[i][j]=='S':
            sx,sy=i,j
        if g[i][j]=='T':
            tx,ty=i,j
def bfs(start_x,start_y,target_x,target_y,grid,height,width):
    dirs=[(0,1),(1,0),(-1,0),(0,-1)]
    dist=[[-1]*width for _ in range(height)]
    q=deque()
    q.append((start_x,start_y))
    dist[start_x][start_y]=0
    while q:
        x,y=q.popleft()
        if x==target_x and y==target_y:
            return dist[x][y]
        for dx,dy in dirs:
            nx,ny=x+dx,y+dy
            if 0<=nx<height and 0<=ny<width:
                if dist[nx][ny]==-1 and grid[nx][ny]!="#" and grid[nx][ny]!="M":
                    dist[nx][ny]=dist[x][y]+1
                    q.append((nx,ny))
        for dx,dy in dirs:
            mx,my=x+dx,y+dy
            nx,ny=mx+dx,my+dy
            if 0<=mx<height and 0<=my<width and grid[mx][my]=="M":
                if 0<=nx<height and 0<=ny<width and grid[nx][ny]!="#" and dist[nx][ny]==-1:
                    dist[nx][ny]=dist[x][y]+1
                    q.append((nx,ny))
    return -1
ans=bfs(sx,sy,tx,ty,g,h,w)
print(ans)
"""
def dfs(i,j,num):
    global ans
    directions1=[(0,1),(1,0),(-1,0),(0,-1)]
    directions2=[(2,0),(-2,0),(0,2),(0,-2)]
    if num>=ans:
        return
    if i<0 or i>=h or j<0 or j>=w:
        return
    if vis[i][j] or s[i][j]=="#" or s[i][j]=="M":
        return
    if s[i][j]=="T":
        ans=min(ans,num)
        return
    vis[i][j]=True
    for di,dj in directions2:
        ni,nj=i+di,j+dj
        mi=(i+ni)//2
        mj=(j+nj)//2
        if 0 <= ni < h and 0 <= nj < w and 0 <= mi < h and 0 <= mj < w:
            if s[mi][mj] == "M":
                dfs(ni, nj, num + 1)
    for di,dj in directions1:
        ni,nj=i+di,j+dj
        if 0<=ni<h and 0 <=nj<w:
            if s[ni][nj] != '#' and s[ni][nj] != 'M':
                dfs(ni,nj,num+1)
    vis[i][j]=False
dfs(sx,sy,0)
"""