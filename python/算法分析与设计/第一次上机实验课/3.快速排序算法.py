def partition(arr,left,right):
    pivot=arr[left]
    l=left
    r=right
    while l<r:
        while l<r and arr[r]>=pivot:
            r-=1
        while l<r and arr[l]<=pivot:
            l+=1
        arr[l],arr[r]=arr[r],arr[l]
    arr[left],arr[l]=arr[l],arr[left]
    return l
def quick_sort(arr,left,right):
    if left>=right:
        return
    pivot_index=partition(arr,left,right)
    quick_sort(arr,left,pivot_index-1)
    quick_sort(arr,pivot_index+1,right)
    return arr
def main():
    arr=[6,1,7,3,5,2,9,4,8]
    ans=quick_sort(arr,0,len(arr)-1)
    print(ans)
if __name__=="__main__":
    main()