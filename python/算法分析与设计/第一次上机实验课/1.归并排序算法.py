def merge(left,right):
    i=j=0
    res=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            res.append(left[i])
            i+=1
        else:
            res.append(right[j])
            j+=1
    res.extend(left[i:]+right[j:])
    return res
def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=merge_sort(arr[:mid])
    right=merge_sort(arr[mid:])
    return merge(left,right)
def main():
    arr=[8,3,2,9,5,1,7,6]
    print(merge_sort(arr))
if __name__=='__main__':
    main()
#平均时间复杂度：O(nlogn)
#总空间复杂度=栈空间复杂度+辅助数组空间复杂度=O(logn)+O(n)=O(n)