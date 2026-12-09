nums=list(map(int,input().split()))
ans1=[]
ans2=[]
def backtrack1(nums,tmp):
    if not nums:
        ans1.append(tmp)
        return
    for i in range(len(nums)):
        backtrack1(nums[:i]+nums[i+1:],tmp+[nums[i]])
backtrack1(nums,[])
print(ans1)
def backtrack2(s,i):
    if i==len(s):
        ans2.append(s[:])
        return
    for j in range(i,len(s)):
        s[i],s[j]=s[j],s[i]
        backtrack2(s,i+1)
        s[i],s[j]=s[j],s[i]
backtrack2(nums,0)
print(ans2)
