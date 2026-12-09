def solutions_1(nums,k):
    n=len(nums)
    pre=[0]*(n+1)
    pre[0]=0
    for i in range(1,n+1):
        pre[i]=pre[i-1]+nums[i-1]
    ans=float('-inf')
    min_s=[float('inf')]*k
    for j,s in enumerate(pre):
        i=j%k
        ans=max(ans,s-min_s[i])
        min_s[i]=min(min_s[i],s)
    return ans
def main():
    nums=[-1,-2,-3,-4,-5]
    k=4
    print(solutions_1(nums,k))
if __name__=="__main__":
    main()