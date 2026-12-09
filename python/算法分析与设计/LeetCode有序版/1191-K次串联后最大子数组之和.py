MOD=10**9+7
def kadane(arr):
    n=len(arr)
    cur_sum=0
    max_sum=0
    for i in range(n):
        if cur_sum<0:
            cur_sum=arr[i]
        else:
            cur_sum=cur_sum+arr[i]
        if cur_sum>max_sum:
            max_sum=cur_sum
    return max_sum
def solution_1(arr,k):
    s=sum(arr)
    lst=arr+arr
    if k<2:
        return kadane(arr)%MOD
    if s>0:#重点注意这个情况
        return (kadane(lst)%MOD+s*(k-2))%MOD
    return kadane(lst)%MOD
def main():
    arr=[1,2]
    k=3
    ans1=solution_1(arr,k)
    print(ans1)
if __name__=="__main__":
    main()
