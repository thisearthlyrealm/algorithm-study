from functools import cache
word1="horse"
word2="ros"
m=len(word1)
n=len(word2)
@cache
def min_distance1(i,j):
    if i<0:
        return j+1
    if j<0:
        return i+1
    if word1[i]==word2[j]:
        return min_distance1(i-1,j-1)
    return min(min_distance1(i-1,j)+1,
               min_distance1(i,j-1)+1,
               min_distance1(i-1,j-1)+1)
print(min_distance1(m-1,n-1))
def min_distance2(word1,word2):
    m=len(word1)
    n=len(word2)
    dp=[[0]*(n+1)for _ in range(m+1)]
    for i in range(1,m+1):
        dp[i][0]=i
    for j in range(1,n+1):
        dp[0][j]=j
    for i in range(1,m+1):
        for j in range(1,n+1):
            if word1[i-1]==word2[j-1]:
                dp[i][j]=dp[i-1][j-1]
            else:
                dp[i][j]=min(dp[i][j-1]+1,
                             dp[i-1][j]+1,
                             dp[i-1][j-1]+1)
    return dp[m][n]
print(min_distance2(word1,word2))
"""
from collections import deque

class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)  # m=word1长度, n=word2长度
        
        # ===================== 1. BFS 初始化 =====================
        queue = deque([(0, 0)])    # 队列：存储 状态(i,j) → 遍历到word1[i]、word2[j]
        visited = {(0, 0)}        # 记录访问过的状态，避免重复搜索（死循环）
        step = 0                  # 记录当前操作步数（编辑距离）
        
        # ===================== 2. BFS 核心循环（层序遍历） =====================
        while queue:  # 队列不为空就继续搜索
            # 👇 关键：按层遍历！每一层 = 1步操作（保证最少步数）
            for _ in range(len(queue)):
                i, j = queue.popleft()  # 取出当前状态
                
                # ===================== 3. 优化：跳过相同字符 =====================
                # 字符相等 → 不用任何操作！直接同时后移
                while i < m and j < n and word1[i] == word2[j]:
                    i += 1
                    j += 1
                
                # ===================== 4. 终止条件：完成转换 =====================
                if i == m and j == n:
                    return step  # 第一次到达终点 → 一定是最少步数！
                
                # ===================== 5. 三种操作 → 三种状态转移 =====================
                next_moves = [
                    (i + 1, j),     # 操作1：删除 word1[i]
                    (i, j + 1),     # 操作2：插入 word2[j] 到 word1
                    (i + 1, j + 1)  # 操作3：替换 word1[i] 为 word2[j]
                ]
                
                # 遍历所有可能的下一步状态
                for ni, nj in next_moves:
                    # 边界检查 + 未访问过 → 加入队列
                    if 0 <= ni <= m and 0 <= nj <= n and (ni, nj) not in visited:
                        visited.add((ni, nj))
                        queue.append((ni, nj))
            
            # ===================== 6. 一层遍历完 → 步数+1 =====================
            step += 1
            
        return step
"""