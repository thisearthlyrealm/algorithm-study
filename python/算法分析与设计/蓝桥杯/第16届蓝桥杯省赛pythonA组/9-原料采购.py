import heapq
import sys
n,m,o=map(int,input().split())
cnt=0
sum_value=0
ret=float('inf')
heap=[]
for _ in range(n):
    a,b,c=map(int,input().split())
    heapq.heappush(heap,(-a,b))
    cnt+=b
    sum_value+=a*b
    while cnt-heap[0][1]>=m:
        top=heapq.heappop(heap)
        cnt-=top[1]
        sum_value+=top[0]*top[1]
    if cnt>=m:
        ret=min(ret,sum_value-(-heap[0][0])*(cnt-m)+o*c)
if ret==float('inf'):
        print(-1)
else:
     print(ret)