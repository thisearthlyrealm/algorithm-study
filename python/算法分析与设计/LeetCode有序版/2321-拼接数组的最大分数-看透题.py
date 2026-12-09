def kadane(lst):
    n=len(lst)
    max_sum=0
    current_sum=0
    for i in range(n):
        current_sum=max(0,current_sum)+lst[i]
        max_sum=max(max_sum,current_sum)
    return max_sum
def solutions_1(nums1,nums2):
    arr1=[]
    arr2=[]
    for i,j in zip(nums1,nums2):
        arr1.append(j-i)
        arr2.append(i-j)
    cnt1=kadane(arr1)
    cnt2=kadane(arr2)
    return max(sum(nums1)+cnt1,
               sum(nums2)+cnt2)
def main():
    nums1=[20,40,20,70,30]
    nums2=[50,20,50,40,20]
    print(solutions_1(nums1,nums2))
if __name__=="__main__":
    main()
