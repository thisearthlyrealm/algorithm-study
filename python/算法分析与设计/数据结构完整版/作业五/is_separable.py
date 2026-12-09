from graph import Graph
from collections import deque
def is_separable(graph):
    """
    判断一个无向图是否是可分离的，即是否是一个二分图（Bipartite Graph）。
    如果可以将图中所有节点分为两个集合，使得每条边连接的两个节点属于不同集合，则返回 True。

    参数：
        graph: dict[str/list] 形式的邻接表，graph[u] 是与 u 相邻的节点列表。

    返回：
        bool: 如果图是二分图（可分离），返回 True；否则返回 False。
    """
    color = {}
    for node in graph:
        if node not in color:
            queue = deque([node])
            color[node] = 0
            while queue:
                u = queue.popleft()
                for v in graph[u]:
                    if v not in color:
                        color[v] = color[u] ^ 1
                        queue.append(v)
                    elif color[v] == color[u]:
                        return False
    return True
    pass