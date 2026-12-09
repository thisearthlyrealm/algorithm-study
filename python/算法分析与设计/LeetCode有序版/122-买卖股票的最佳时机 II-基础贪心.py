price=list(map(int,input().split()))
n=len(price)
ans=0
for i in range(1,n):
    if price[i]>price[i-1]:
        ans+=price[i]-price[i-1]
print(ans)
