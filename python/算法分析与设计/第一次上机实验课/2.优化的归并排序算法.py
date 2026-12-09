def insertion_sort(arr,left,right):
    for i in range(left+1,right+1):
        key=arr[i]
        j=i-1
        while j>=left and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr
def merge(arr,left,mid,right):
    temp=[]
    i=left
    j=mid+1
    while i<=mid and j<=right:
        if arr[i]<=arr[j]:
            temp.append(arr[i])
            i+=1
        else:
            temp.append(arr[j])
            j+=1
    temp.extend(left[i:mid+1]+right[j:right+1])
    for idx in range(len(temp)):
        arr[left+idx]=temp[idx]
def Tim_style_sort(arr,left=0,right=None,threshold=32):
    if right is None:
        right=len(arr)-1
    if right-left+1<=threshold:
        insertion_sort(arr,left,right)
        return
    else:
        mid=(left+right)//2
        Tim_style_sort(arr,left,mid,threshold)
        Tim_style_sort(arr,mid+1,right,threshold)
        return merge(arr,left,mid,right)
def main():
    arr=[8,3,2,9,5,1,7,6,4,10,12,33,22,19,88,2]
    Tim_style_sort(arr)
    print(arr)
if __name__=='__main__':
    main()