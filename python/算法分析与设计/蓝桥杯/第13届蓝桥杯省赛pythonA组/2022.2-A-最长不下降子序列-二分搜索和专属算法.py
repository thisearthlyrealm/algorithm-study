def longest_not_decline_subsequence(lst):
    n=len(lst)
    ends=[]
    for i in range(n):
        find=binary_search_small_left_bound(ends,lst[i])
        if find==-1:
            ends.append(lst[i])
        if find!=-1:
            ends[find]=lst[i]
    return len(ends)
def longest_not_increasing_subsequence(lst):
    n=len(lst)
    ends=[]
    for i in range(n):
        find=binary_search_big_left_bound(ends,lst[i])
        if find==-1:
            ends.append(lst[i])
        if find!=-1:
            ends[find]=lst[i]
    return len(ends)
def binary_search_big_left_bound(lst,s):
    left=0
    right=len(lst)-1
    ans=-1
    while left<=right:
        mid=(left+right)//2
        if s>=lst[mid]:
            ans=mid
            left=mid+1
        else:
            right=mid+1
    return ans
def binary_search_small_left_bound(lst,s):
    left=0
    right=len(lst)-1
    ans=-1
    while left<=right:
        mid=(left+right)//2
        if s<=lst[mid]:
            ans=mid
            right=mid-1
        else:
            left=mid+1
    return ans
N,K=map(int,input().split())
nums=list(map(int,input().split()))
len_val=0
ans=0
ends=[]
n=N
i=0
j=K
while i<n and j<n:
    right=binary_search_big_left_bound(ends,nums[j])
    find=binary_search_small_left_bound(ends,nums[j])
    left=len_val if find==-1 else find
    find=binary_search_small_left_bound(ends,nums[i])
    if find==-1:
        ends.append(nums[i])
        len_val+=1
    else:
        ends[find]=nums[i]
    i+=1
    j+=1
    ans=max(ans,left+K+right)
print(ans)