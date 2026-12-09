nums=[9,6,4,2,3,5,7,0,1]
n=len(nums)
a=sum(nums)
def add(n):
    return (1+n)*n//2
ans=add(n)-sum(nums)
print(ans if ans>0 else -1)
def missingNumber(nums):
    res = 0          # 结果初始化为0
    n = len(nums)    # 数组长度 = n

    # 核心循环
    for i in range(n):
        res ^= i ^ nums[i]

    # 最后再异或 n
    res ^= n

    return res