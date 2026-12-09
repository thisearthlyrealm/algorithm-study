import sys
input = sys.stdin.readline        # 输入加速
sys.setrecursionlimit(1 << 25)    # 防DFS爆栈
data = list(map(int, sys.stdin.read().split()))  # 极速读全部
import math
math.gcd(a,b)    # 最大公约数
math.factorial(n)# 阶乘
math.sqrt(x)     # 平方根
math.inf         # 无穷大（最短路）
math.pi          # 圆周率
import heapq
heapq.heappush(heap, x)  # 插入
heapq.heappop(heap)      # 取最小
heapq.heapify(arr)        # 列表转堆
from collections import deque, Counter, defaultdict
import bisect
bisect.bisect_left(a, x)  # 第一个 >=x 的位置
bisect.bisect_right(a, x) # 第一个 >x 的位置
from functools import lru_cache
@lru_cache(maxsize=None)
def dfs(x): ...
import copy
b = copy.deepcopy(a)