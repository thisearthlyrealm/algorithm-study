import unittest
from graph import Graph 
from is_separable import is_separable
class Test_SeparableEnemy(unittest.TestCase): #提供的测试用例
    def test_simple0(self):
        # 测试：空图应当是可分离的
        g=Graph()
        self.assertEqual(True,is_separable(g))
    def test_star(self):
        # 测试：星型图（一个中心连接多个叶子）应当是可分离的
        g=Graph()
        g.add_edge("A", "B")
        g.add_edge("A", "C")
        g.add_edge("A", "D")

        g.add_edge("B", "A")
        g.add_edge("C", "A")
        g.add_edge("D", "A")
        self.assertEqual(True,is_separable(g))
    def test_simple1(self):
        # 测试：含有奇数环（三角形），不应为可分离的
        g=Graph()
        g.add_edge("A", "B")
        g.add_edge("A", "C")
        g.add_edge("A", "D")
        g.add_edge("C", "D")
        g.add_edge("B", "A")
        g.add_edge("C", "A")
        g.add_edge("D", "A")
        g.add_edge("D", "C")
        print(g)
        self.assertEqual(False,is_separable(g))
    def test_simple2(self):
        # 测试：两个不相连的边，属于不同分量，且每个是可分离的
        g=Graph()
        g.add_edge("A", "B")
        g.add_edge("C", "D")
        g.add_edge("B", "A")
        g.add_edge("D", "C")
        self.assertEqual(True,is_separable(g))
    def test_simple3(self):
        # 测试：三点形成偶环 + 一点连接两点形成奇环，不可分离
        g=Graph()
        g.add_edge("A", "B")
        g.add_edge("C", "D")
        g.add_edge("E", "D")
        g.add_edge("E", "C")

        g.add_edge("B", "A")
        g.add_edge("D", "C")
        g.add_edge("D", "E")
        g.add_edge("C", "E")
        self.assertEqual(False,is_separable(g))
    def test_simple_more1(self):
        # 测试：四个顶点构成的偶环（A-B-C-D-A），是可分离的
        g=Graph()
        g.add_edge('A', 'B')
        g.add_edge('B', 'C')
        g.add_edge('C', 'D')
        g.add_edge('D', 'A')

        g.add_edge('B', 'A')
        g.add_edge('C', 'B')
        g.add_edge('D', 'C')
        g.add_edge('A', 'D')
        self.assertEqual(True,is_separable(g))
    def test_simple_more2(self):
        # 测试：五个顶点构成的奇环（A-B-C-D-E-A），不是可分离的
        g=Graph()
        g.add_edge('A', 'B')
        g.add_edge('B', 'C')
        g.add_edge('C', 'D')
        g.add_edge('D', 'E')
        g.add_edge('A', 'E')

        g.add_edge('B', 'A')
        g.add_edge('C', 'B')
        g.add_edge('D', 'C')
        g.add_edge('E', 'D')
        g.add_edge('E', 'A')
        self.assertEqual(False,is_separable(g))
    def test_simple_file2(self):
        # 测试：五点链式结构 A-B-C-D-E，是可分离的
        g=Graph()
        g.add_edge('A', 'B')
        g.add_edge('B', 'C')
        g.add_edge('C', 'D')
        g.add_edge('D', 'E')

        g.add_edge('B', 'A')
        g.add_edge('C', 'B')
        g.add_edge('D', 'C')
        g.add_edge('E', 'D')
        self.assertEqual(True,is_separable(g))
    def test_simple_file3(self):
        # 测试：水果图结构（多个连接混杂，含奇环），不是可分离的
        g=Graph()
        g.add_edge('Apple', 'Banana')
        g.add_edge('Banana', 'Cranberry')
        g.add_edge('Cranberry', 'Durian')
        g.add_edge('Cranberry', 'Grape')
        g.add_edge('Eggplant', 'Durian')
        g.add_edge('Fig', 'Grape')
        g.add_edge('Eggplant', 'Apple')
        g.add_edge('Banana', 'Fig')

        g.add_edge('Banana', 'Apple')
        g.add_edge('Cranberry', 'Banana')
        g.add_edge('Durian', 'Cranberry')
        g.add_edge('Grape', 'Cranberry')
        g.add_edge('Durian', 'Eggplant')
        g.add_edge('Grape', 'Fig')
        g.add_edge('Apple', 'Eggplant')
        g.add_edge('Fig', 'Banana')
        self.assertEqual(False,is_separable(g))
if __name__ == "__main__":
    unittest.main()