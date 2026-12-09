#a, b = divmod(p, mid)   a是商，b是常数
#math.ceil(total / (h - n))    向上取整
piles=list(map(int,input().split()))
h=int(input())
left=1
right=max(piles)
while left<right:
    mid=(left+right)//2
    if sum((p+mid-1)//mid for p in piles)>h:
        left=mid+1
    else:
        right=mid
print(left)