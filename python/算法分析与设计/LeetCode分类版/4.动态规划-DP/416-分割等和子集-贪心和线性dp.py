nums=[1,5,11,5]
nums.sort()
def cut(nums):
    s=sum(nums)
    if s%2==0:
        return False
    