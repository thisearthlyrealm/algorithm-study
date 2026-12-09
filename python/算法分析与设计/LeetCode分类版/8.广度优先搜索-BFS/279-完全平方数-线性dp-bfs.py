import math
import sys
from collections import deque
def solution_dp(n):
    inf=float('inf')
    dp=[inf]*(n+1)
    dp[0]=0
    dp[1]=1
    for i in range(2,n+1):
        for j in range(1,math.isqrt(i)+1):
            dp[i]=min(dp[i],dp[i-j*j]+1)
    return dp[n]
def solution_bfs(n):
    inf=float('inf')
    squares=[]
    for i in range(1,math.isqrt(n)+1):
        squares.append(i**2)
    visited=[False]*(n+1)
    q=deque()
    q.append((0,0))
    visited[0]=True
    while q:
        t=q.popleft()
        if t[0]==n:
            return t[1]
        for i in squares:
            if t[0]+i<=n and not visited[t[0]+i]:
                q.append((t[0]+i,t[1]+1))
                visited[t[0]+i]=True
def main():
    input=sys.stdin.readline
    n=int(input())
    print(solution_dp(n))
    print(solution_bfs(n))
if __name__=="__main__":
    main()