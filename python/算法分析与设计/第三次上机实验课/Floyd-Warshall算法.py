inf=float('inf')
def Floyd_Warshall(weights):
    n=len(weights)
    dist=[row[:] for row in weights]
    next_node=[[-1]*n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if weights[i][j]!=inf:
                next_node[i][j]=j
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k]+dist[k][j]<dist[i][j]-1e-12:
                    dist[i][j]=dist[i][k]+dist[k][j]
                    next_node[i][j]=next_node[i][k]
    return dist,next_node
def reconstruct(next_node,i,j):
    if next_node==-1:
        return []
    path=[i]
    while i!=j:
        i=next_node[i][j]
        path.append(i)
    return path
def main():
    INF = float('inf')
    weights = [
        [0, 3, 6, 10],
        [INF, 0, 2, INF],
        [INF, INF, 0, 1],
        [4, INF, INF, 0]
    ]
    dist, next_node = Floyd_Warshall(weights)
    print("最短距离矩阵：")
    for row in dist:
        print(["%.2f" % v if v != INF else "INF" for v in row])
    print("\n后继矩阵（next_node）：")
    for row in next_node:
        print(row)
    print("\n路径重建示例：")
    pairs = [(0, 3), (1, 0), (3, 2)]
    for s, t in pairs:
        path = reconstruct(next_node, s, t)
        if path:
            print(f"{s} -> {t} 的最短路径为: {' -> '.join(map(str, path))}")
        else:
            print(f"{s} -> {t} 不可达，路径为空。")
    print("\n距离验证：")
    for s, t in pairs:
        path = reconstruct(next_node, s, t)
        if path:
            # 计算路径总距离
            total = 0
            for k in range(len(path) - 1):
                u, v = path[k], path[k+1]
                total += weights[u][v]
            print(f"{s} -> {t}: 算法距离 = {dist[s][t]}, 路径距离 = {total}")
if __name__ == "__main__":
    main()
