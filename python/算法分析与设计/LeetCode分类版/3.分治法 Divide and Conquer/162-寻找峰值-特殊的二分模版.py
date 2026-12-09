nums=list(map(int,input().split()))
left,right=-1,len(nums)
while left+1<right:
    mid=(left+right)//2
    if nums[mid]>nums[mid+1]:
        right=mid
    else:
        left=mid
print(right)
#这是为了求一个转折点，具有完全不同的判断条件，
# 因此采用开区间和相隔1的循环条件。