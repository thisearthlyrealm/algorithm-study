from collections import deque
import sys
def get_input():
    input=sys.stdin.readline
    n=int(input())
    s=list(map(int,input().split()))
    return n,[0]+s
def is_impossible(n,s):
    if sum(s[1:])!=2*(n-1):
        return True
    return False
def solution(n,s):
    q1=deque()
    q2=deque()
    for i in range(1,n+1):
        if s[i]==1:
            q1.append(i)
        else:
            q2.append(i)
    edges=[]
    while q2:
        u=q1.popleft()
        v=q2.popleft()
        edges.append((u,v))
        s[v]-=1
        s[u]-=1
        if s[v]==1:
            q1.append(v)
        else:
            q2.append(v)
    x=q1.popleft()
    y=q1.popleft()
    edges.append((x,y))
    return edges
def main():
    n,s=get_input()
    if is_impossible(n,s):
        print(-1)
        exit()
    ans=solution(n,s)
    for i,j in ans:
        print(i,j)
if __name__=="__main__":
    main()
