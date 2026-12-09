def add(n):
    return (1+n)*n/2
def multiply(n):
    if n==1:
        return 1
    i=2
    ans=1
    while i<=n:
        ans*=i
        i+=1
    return ans
b=2024041331404202
ans=0
for i in range(1,11):
    if (add(i)-multiply(i))%100==0:
        ans+=1
print(ans)
for i in range(11,b+1):
    if add(i)%100==0:
        ans+=1
print(ans)
