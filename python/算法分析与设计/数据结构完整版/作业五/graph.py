class Vertex:
    """
    表示图中的一个顶点（节点）。
    每个顶点包含一个唯一的 key 作为标识，并维护一个邻接表 neighbors，
    表示从该顶点出发的边以及对应的权值。
    """

    def __init__(self, key):
        self.key = key
        self.neighbors = {}   # 字典：邻接顶点 -> 权值

    def get_neighbor(self, other):
        """
        获取从当前顶点到顶点 other 的边的权值。
        若该边不存在，返回 None。
        时间复杂度：O(1)
        """
        return self.neighbors.get(other, None)  # 如果边(self,other)存在，返回权值，否则返回None

    def set_neighbor(self, other, weight=0):
        """
        设置从当前顶点到顶点 other 的边的权值。
        如果边不存在，则创建；如果存在，则更新权值。
        时间复杂度：O(1)
        """
        self.neighbors[other] = weight

    def __repr__(self):
        """
        用于调试时的打印表示。
        """
        return f"Vertex({repr(self.key)})"

    def __str__(self):
        """
        用户可读的字符串表示。
        """
        return str(self.key)

    def get_neighbors(self):
        """
        返回所有邻接顶点（即有边相连的顶点）。
        时间复杂度：O(d)，d 为当前顶点的度数。
        """
        return self.neighbors.keys()

    def get_key(self):
        """返回当前顶点的 key。"""
        return self.key

    def __eq__(self, other):
        """
        判断两个顶点是否相等（依据 key 相同）。
        """
        if self is other:
            return True
        if type(self) is not type(other):
            return False
        return self.key == other.key

    def __hash__(self):
        """
        使顶点可以作为字典的键或集合中的元素。
        """
        return hash(self.key)

    def __lt__(self, other):
        """
        小于比较（用于优先队列等结构）。
        """
        return self.key < other.key

    def __getitem__(self,other):
        """
        允许通过 v[other] 获取边的权值。
        等价于 get_neighbor(other)。
        """
        return self.get_neighbor(other)

    def __setitem__(self,other,weight=0):
        """
        允许通过 v[other] = weight 的形式设置边的权值。
        等价于 set_neighbor(other, weight)。
        """
        return self.set_neighbor(other,weight)

class Graph:
    """
    使用邻接表表示的有向图结构。
    顶点由 key 唯一标识，边通过顶点对象的 neighbors 属性实现。
    """

    def __init__(self):
        self.vertices = {}  # key -> Vertex 实例的映射

    def __str__(self):
        """
        打印图中所有顶点及其邻接边的权值。
        """
        return (str([str(self.vertices[u])
        + " 权值："
        + str([self.vertices[u].neighbors[v] for v in self.vertices[u].neighbors])
        for u in self.vertices]))

    def __iter__(self):
        """允许图对象可被直接迭代（返回所有顶点对象）"""
        return iter(self.vertices.values())

    def __contains__(self, key):
        """判断顶点是否在图中"""
        return key in self.vertices

    def __len__(self):
        """返回图中顶点数量"""
        return len(self.vertices)

    def neighbors(self, key):
        """返回 key 顶点的所有邻接顶点"""
        Vert=self.get_vertex(key)
        return Vert.get_neighbors() if Vert else []

    def __getitem__(self, v):
        """
        支持 G[v] 的写法，返回顶点 v 的邻接字典。
        可以传 key 或 Vertex 对象。
        """
        if isinstance(v, Vertex):
            return v.neighbors
        else:
            V=self.get_vertex(v)
            return V.neighbors if v else None

    def get_vertex(self, key):
        """返回 key 对应的顶点对象，若不存在则返回 None"""
        if key is None:
            raise ValueError("None 不能作为顶点关键字")
        return self.vertices.get(key, None)

    def add_vertex(self, key):
        """向图中添加一个顶点，如果已存在则跳过"""
        if key is None:
            raise ValueError("None 不能作为顶点关键字")
        if  key not in self.vertices:
            self.vertices[key] = Vertex(key)

    def remove_vertex(self, key):
        """
        删除图中的一个顶点及所有相关的边。
        时间复杂度：O(n)
        """
        if key not in self.vertices:
            return None
        vertex_to_remove=self.vertices[key]
        for u in self.vertices.values():
            if vertex_to_remove in u.neighbors:
                del u.neighbors[vertex_to_remove]
        del self.vertices[key]
        pass

    def get_keys(self):
        """返回所有顶点的 key 值集合"""
        return self.vertices.keys()

    def number_of_vertices(self):
        """返回顶点数（同 len）"""
        return len(self.vertices)

    def has_vertex(self, key):
        """判断图中是否存在给定 key 的顶点"""
        if key is None:
            raise ValueError("None 不能作为顶点关键字")
        return key in self.vertices

    def add_edge(self, u_of_edge, v_of_edge, weight=0):
        """
        添加边 (u, v) 并设置权值，若顶点不存在则自动添加。
        不允许自环。
        """
        if u_of_edge == v_of_edge:
            return
        if u_of_edge not in self.vertices:
            self.add_vertex(u_of_edge)
        if v_of_edge not in self.vertices:
            self.add_vertex(v_of_edge)
        self.vertices[u_of_edge][self.vertices[v_of_edge]]=weight

    def get_edge(self, u_of_edge, v_of_edge):
        """返回 (from, to, weight) 元组，若边不存在则返回 None
            时间复杂度：O(1)。"""
        Vert_U=self.get_vertex(u_of_edge)
        Vert_V=self.get_vertex(v_of_edge)
        if not Vert_U or not Vert_V:
            return Vert_U, Vert_V, None
        return Vert_U, Vert_V, Vert_U.get_neighbor(Vert_V)

    def remove_edge(self,from_vert,to_vert):
        """删除边 (u, v)（如果存在）"""
        Vert_from, Vert_to, weight = self.get_edge(from_vert, to_vert)
        if Vert_from and Vert_to and Vert_to in Vert_from.get_neighbors():
            Vert_from.neighbors.pop(Vert_to)

    def has_edge(self, u, v):
        """判断是否存在边 (u, v)"""
        Vert_U=self.get_vertex(u)
        Vert_V=self.get_vertex(v)
        if not Vert_U or not Vert_V:
            return False
        return Vert_V in Vert_U.neighbors

    def get_weight(self, u, v):
        """返回边 (u, v) 的权值，如果边或顶点不存在，返回 None。
           时间复杂度：O(1)。"""
        Vert_U=self.get_vertex(u)
        Vert_V=self.get_vertex(v)
        if Vert_U and Vert_V:
            return Vert_U.get_neighbor(Vert_V)

    def get_edges(self):
        """
        获取图中所有边的集合。
        返回格式：set of (str(u), str(v), weight)
        时间复杂度：O(n + e)
        """
        edgeset=set()
        for u in self:
            for v in u.neighbors:
                edgeset.add((str(u), str(v), u[v]))
        return edgeset

    def clear(self):
        """清空图结构，包括所有顶点和边"""
        for u in self:
            u.neighbors.clear()
        self.vertices.clear()

    def size(self)->int:
        """
        返回有向边数（不重复计算）。
        时间复杂度：O(n)
        """
        edgeNum=0
        for u in self.vertices:
            edgeNum += len(self.vertices[u].neighbors)
        return edgeNum
