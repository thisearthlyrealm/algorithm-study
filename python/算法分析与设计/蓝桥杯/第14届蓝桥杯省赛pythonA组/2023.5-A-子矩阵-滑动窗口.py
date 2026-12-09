from collections import deque
def sliding_window_1d_max(row,k):
    lst=[]
    q=deque()
    for i,num in enumerate(row):
        while q and row[q[-1]]<=num:
            q.pop()
        q.append(i)
        if q[0]<i-k+1:
            q.popleft()
        if i>=k-1:
            lst.append(row[q[0]])
    return lst
def sliding_window_1d_min(row,k):
    lst=[]
    q=deque()
    for i,num in enumerate(row):
        while q and row[q[-1]]>=num:
            q.pop()
        q.append(i)
        if q[0]<i-k+1:
            q.popleft()
        if i>=k-1:
            lst.append(row[q[0]])
    return lst
def sliding_window_2d_max(matrix,a,b):
    lsthang=[]
    for row in matrix:
        lsthang.append(sliding_window_1d_max(row,b))
    lstlie=[]
    for x in range(len(lsthang[0])):
        lie=[lsthang[y][x] for y in range(len(lsthang))]
        lstlie.extend(sliding_window_1d_max(lie,a))
    return lstlie
def sliding_window_2d_min(matrix,a,b):
    lsthang=[]
    for row in matrix:
        lsthang.append(sliding_window_1d_min(row,b))
    lstlie=[]
    for x in range(len(lsthang[0])):
        lie=[lsthang[y][x] for y in range(len(lsthang))]
        lstlie.extend(sliding_window_1d_min(lie,a))
    return lstlie
n=int(input("请输入行数"))
m=int(input("请输入列数"))
a=int(input("请输入子矩阵行数"))
b=int(input("请输入子矩阵列数"))
matrix=[]
for _ in range(n):
    row=list(map(int,input().split()))
    if len(row)>m:
        print("错误")
    matrix.append(row)
max_list=sliding_window_2d_max(matrix,a,b)
min_list=sliding_window_2d_min(matrix,a,b)
total=0
for mx,mn in zip(max_list,min_list):
    total+=mx*mn
print(total)