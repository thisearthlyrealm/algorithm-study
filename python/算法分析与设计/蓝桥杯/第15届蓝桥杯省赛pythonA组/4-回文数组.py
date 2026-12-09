n=int(input())
lst=list(map(int,input().split()))
ans=0
left=0
right=len(lst)-1
while left<right:
    if lst[left]==lst[right]:
        left+=1
        right-=1
    else:
        cha=abs(lst[left]-lst[right])
        ans+=cha
        if (lst[left]<lst[right] and lst[left+1]<lst[right-1]) or (lst[left]>lst[right] and lst[left+1]>lst[right-1]):
            if lst[left]<lst[right]:
                lst[left+1]=min(lst[left+1]+cha,lst[right-1])
            else:
                lst[right-1]=min(lst[right-1]+cha,lst[left+1])
        left+=1
        right-=1
print(ans)