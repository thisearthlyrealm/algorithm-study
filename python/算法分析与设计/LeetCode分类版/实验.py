import collections
nums=[2,2,3,3,3,4]
c=collections.Counter(nums)
c_sort=sorted(c.items(),key=lambda x:x[0])
print(c)