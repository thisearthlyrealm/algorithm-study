gas=list(map(int,input().split()))
cost=list(map(int,input().split()))
n=len(gas)
a=[]
for i in range(n):
    a.append(gas[i]-cost[i])
if sum(a)<0:
    print(-1)
ans=0
start=0
for i in range(n):
    ans+=a[i]
    if ans<0:
        ans=0
        start=i+1
print(start)

