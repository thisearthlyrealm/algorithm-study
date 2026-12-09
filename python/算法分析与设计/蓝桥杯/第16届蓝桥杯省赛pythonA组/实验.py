import heapq
import sys

n,m,o = map(int, input().split())

cnt = 0
sum_value = 0
ret = 2e18 #极大常数
heap = []

for _ in range(n):
    a,b,c = map(int, input().split())
    # 将单价取负值以模拟大根堆# python默认调整为小根堆
    heapq.heappush(heap, (-a, b))
    cnt += b
    sum_value += a * b

    # 减去（单价最高的）之后仍要满足m个货物，确保把去掉后堆里相对便宜的也能满足，以免把相对便宜的先pop了后发现后面输入的更贵
    while cnt - heap[0][1] >= m:
        # 移除堆顶的货物（单价最高的）
        top = heapq.heappop(heap)
        cnt -= top[1]
        sum_value += top[0] * top[1]

    #如果cnt > m，说明目前方案已经能把车填满，先把这个方案要花的钱算出来，如果后面要走更远的地方的方案更贵就不替换最终价格，因为输入确保路程从近到远，所以这一步相当与避免了把价格便宜但路程很远导致总成本更高的方案算进来
    if cnt >= m:
        # 计算当前组合的最小成本
        # 堆总值 - 堆顶单价 * 堆顶数量 + 单位路费 * 路程（输入的路程是按顺序从小到大所有这个c肯定是目前方案最远点路程，而且回来不用钱，所以要钱的总路程就是起点到当前方案最远点的路程）
        ret = min(ret, sum_value - (-heap[0][0]) * (cnt - m) + o * c)

if ret == 2e18:
    print(-1)
else:
    print(ret)