from collections import deque


def main():
    # 直接用 input() 读取，不用 sys.stdin.read
    # 第一行：读 n, m, k
    n, m, k = map(int, input().split())

    # 初始化并查集
    # 左点: 1 ~ n
    # 右点: n+1 ~ n+m
    size = n + m + 10
    parent = list(range(size))

    def find(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]  # 路径压缩
            u = parent[u]
        return u

    def union(u, v):
        u_root = find(u)
        v_root = find(v)
        if u_root != v_root:
            parent[v_root] = u_root

    edges = []  # 保存所有边

    # 读 k 行边
    for _ in range(k):
        # 每行读两个数 x, y
        x, y = map(int, input().split())
        # 合并左点 x 和右点 n+y
        union(x, n + y)
        edges.append((x, y))

    # 统计每个连通块的左、右点数量
    L = [0] * size  # L[root] 为连通块内左点数
    R = [0] * size  # R[root] 为连通块内右点数

    # 遍历所有左点
    for i in range(1, n + 1):
        L[find(i)] += 1

    # 遍历所有右点
    for i in range(1, m + 1):
        R[find(n + i)] += 1

    # 统计每个连通块的初始边数
    E = [0] * size
    for x, y in edges:
        E[find(x)] += 1

    # 计算总可操作次数
    total = 0
    vis = set()

    # 遍历所有左点的根，避免重复计算同一个连通块
    for i in range(1, n + 1):
        root = find(i)
        if root not in vis:
            vis.add(root)
            total += L[root] * R[root] - E[root]

    # 判断胜负
    if total % 2 == 1:
        print("Arkham")
    else:
        print("Yightek")


if __name__ == "__main__":
    main()
