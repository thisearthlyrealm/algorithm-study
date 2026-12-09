import unittest
from graph import Graph
class Test_Graph_RemoveVertex(unittest.TestCase):
    """测试 Graph 类中 remove_vertex 方法的行为"""

    def test_isolated_node(self):
        """测试：删除一个不连边的孤立顶点"""
        g=Graph()
        g.add_vertex(1)
        g.add_vertex(2)
        g.add_vertex(3)
        g.remove_vertex(2)
        self.assertEqual(False,g.has_vertex(2))
        self.assertEqual(len(g), 2)
        self.assertEqual(g.size(), 0)
    def test_leaf_node(self):
        """测试：删除一个具有出边和入边的非孤立顶点（叶子节点是相对于逻辑而言）"""
        g=Graph()
        g.add_edge("A", "B")
        g.add_edge("A", "C")

        g.add_edge("B", "A")
        g.add_edge("C", "A")
        g.remove_vertex("A")
        self.assertEqual(False,g.has_vertex("A"))
        self.assertEqual(0,g.size()) # 所有边都应被删除
        self.assertEqual(2,len(g)) # B, C 仍保留
    def test_star_center(self):
        """测试：删除中心顶点，断开所有放射边"""
        g=Graph()
        g.add_edge("A", "B")
        g.add_edge("A", "C")
        g.add_edge("A", "D")

        g.add_edge("B", "A")
        g.add_edge("C", "A")
        g.add_edge("D", "A")
        g.remove_vertex("A")
        self.assertEqual(False,g.has_vertex("A"))
        self.assertEqual(0,g.size()) # 所有与 A 相连的边应全部删除
        self.assertEqual(3,len(g)) # B, C, D 仍然存在
    def test_cycle_node(self):
        """测试：删除环结构中的一个节点"""
        g=Graph()
        g.add_edge("A", "B")
        g.add_edge("B", "C")
        g.add_edge("C", "A")

        g.add_edge("B", "A")
        g.add_edge("C", "B")
        g.add_edge("A", "C")
        g.remove_vertex("B")
        self.assertEqual(False,g.has_vertex("B"))
        self.assertEqual(2,g.size()) # 仅剩 A->C 和 C->A。仅剩一条无向边，即两条有向边。
        self.assertEqual(2,len(g))   # A 和 C
    def test_directed_graph(self):
        """测试：从有向图中删除一个具有入度和出度的顶点"""
        g=Graph()
        g.add_edge("A", "B")
        g.add_edge("C", "B")
        g.add_edge("B", "D")

        g.remove_vertex("B")
        self.assertEqual(False,g.has_vertex("B"))
        self.assertEqual(False,"B" in g["A"])   # 边 A->B 被移除
        self.assertEqual(False,"B" in g["C"])  # 边 C->B 被移除
        self.assertEqual(3,len(g))  # A, C, D
        self.assertEqual(0,g.size())  # 所有与 B 相关的边都应被删除
if __name__ == "__main__":
    unittest.main()
    