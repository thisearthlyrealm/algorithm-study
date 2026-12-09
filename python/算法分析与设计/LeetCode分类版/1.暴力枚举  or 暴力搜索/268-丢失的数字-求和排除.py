nums=[9,6,4,2,3,5,7,0,1]
n=len(nums)
a=sum(nums)
def add(n):
    return (1+n)*n//2
ans=add(n)-sum(nums)
print(ans if ans>0 else -1)