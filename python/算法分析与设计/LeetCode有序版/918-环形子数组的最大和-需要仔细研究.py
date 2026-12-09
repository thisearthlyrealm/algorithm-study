def solutions_1(nums):
    max_sum=float('-inf')
    current_max_sum=0
    min_sum=float('inf')
    current_min_sum=0
    for i in nums:
        current_max_sum=max(current_max_sum,0)+i
        max_sum=max(max_sum,current_max_sum)
        current_min_sum=min(current_min_sum,0)+i
        min_sum=min(min_sum,current_min_sum)
    if max_sum<0:
        return max_sum
    return max(max_sum,sum(nums)-min_sum)
def main():
    nums=[1,-2,3,-2]
    ans1=solutions_1(nums)
    print(ans1)
if __name__=="__main__":
    main()