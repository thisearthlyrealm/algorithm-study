flowerbed=list(map(int,input().split()))
n=int(input())
s=len(flowerbed)
ans=0
for i in range(s):
    if flowerbed[i]==0:
        left_ok=(i==0) or (flowerbed[i-1]==0)
        right_ok=(i==s-1) or (flowerbed[i+1]==0)
        if left_ok and right_ok:
            ans+=1
            flowerbed[i]=0
print(ans>=n)