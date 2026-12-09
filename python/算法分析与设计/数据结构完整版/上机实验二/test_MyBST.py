# 本文件旨在测试平衡二叉搜索树MyBST。
# 作者：郭艳(guoyan49@cug.edu.cn)
# 日期：2025-10-30

import math
from MyBST import MyBST
import unittest
class TestMyBST(unittest.TestCase):
    def setUp(self):
        #初始化测试用例#
        self.tree = MyBST()
        data = [(10, "A"), (5, "B"), (15, "C"), (3, "D"), (7, "E"), (12, "F"), (18, "G")]
        for item in data:
            self.tree.height_banlance_add(item)

    def test_insert_properties(self):
        #测试树的插入、长度和高度 (insert、__len__和height)#
        self.assertEqual(len(self.tree), 7, "在插入7个元素后，树的长度应该是7")
        self.assertEqual(self.tree.height(), 3, f"期待树高是3, 实际是{self.tree.height()}")

    def test_isBST(self):
        #测试是否是二叉搜索树 (isBST)#
        self.assertTrue(self.tree.isBST(), "树是一棵有效的二叉搜索树")

        # 手动破坏树结构，验证isBST能否检测出问题
        self.tree._root.left.data = (20, "H")
        self.assertEqual(self.tree.isBST(), False,"在破坏树结构后，树不是二叉搜索树")

    def test_traversal(self):
        #测试中序遍历 (inorder_traversal)#
        result = self.tree.inorder_traversal()
        expected = [(3, "D"), (5, "B"), (7, "E"), (10, "A"), (12, "F"), (15, "C"), (18, "G")]
        self.assertTrue(result==expected, f"中序遍历应该是 {expected}，实际是{result}")
        #测试前序遍历 (preorder_traversal)#
        result = self.tree.preorder_traversal()
        expected = [(10, "A"), (5, "B"), (3, "D"), (7, "E"), (15, "C"), (12, "F"), (18, "G")]
        self.assertTrue(result==expected, f"前序遍历应该是 {expected}，实际是{result}")

    def test_find(self):
        self.assertEqual(bool(self.tree.find((10, "A"))), not None,"查找存在的元素1")
        self.assertEqual(bool(self.tree.find((5, "B"))), not None,"查找存在的元素2")
        self.assertEqual(bool(self.tree.find((15, "C"))),not None,"查找存在的元素3")

        self.assertEqual(self.tree.find((10, "B")),None,"查找不存在的元素1")
        self.assertEqual(self.tree.find((30, "A")),None,"查找不存在的元素2")

    def test_deletion(self):
        tree = MyBST()
        tree.height_banlance_add((50, "A"))
        tree.height_banlance_add((30, "B"))
        tree.height_banlance_add((70, "C"))
        tree.height_banlance_add((20, "D"))
        tree.height_banlance_add((40, "E"))

        tree.height_banlance_remove((30, "B"))  # 删除有两个子节点的节点
        in_order = tree.inorder_traversal()
        self.assertEqual(in_order,[(20, "D"), (40, "E"), (50, "A"), (70, "C")],"删除：有两个子节点的节点")

        tree.height_banlance_remove((50, "A"))  # 删除根节点
        pre_order = tree.preorder_traversal()
        self.assertEqual(pre_order,[(40, "E"), (20, "D"), (70, "C")],"删除：根节点")

    def test_edge_cases(self):
        tree = MyBST()

        # 测试空树操作
        self.assertEqual(tree.find(10),None,"空树的查找")
        self.assertEqual(tree.height() , 0,"空树的高度")

        # 测试重复值插入（根据设计决定是否允许重复值）
        tree.height_banlance_add(10)
        tree.height_banlance_add(10)  # 假设不支持重复（重复则忽略）
        self.assertEqual(bool(tree.find(10)),not None,"测试重复值插入后的查找")

        # 测试单节点删除
        tree.height_banlance_remove(10)
        self.assertEqual(tree.height(),0,"删除最后一个结点")

    def test_rebalance_few(self):
        # 插入元素，触发平衡
        tree=MyBST()
        data=[]
        for i in range(7):
            d=(i,f"v_{i}")
            data.append(d)
            tree.height_banlance_add(d)
            if i == 2:  # 树高超过 3 时触发平衡
                self.assertEqual(tree.height(),2, f"期待树高是2, 实际是 {tree.height() }")
            self.assertEqual(len(tree),i+1,f"test len 应是{i+1}，实际是{len(tree)}")#树的长度
            self.assertEqual(tree.isBST(),True,f"Test isBST {i+1}")#检查是否是二叉搜索树
            self.assertEqual(tree.isBalanced(),True,f"Test isBalanced {i+1}")#检查是否平衡
            if(bool(tree)):
                self.assertEqual(abs(MyBST(other=tree._root.left).height()-MyBST(other=tree._root.right).height())<=1,True,f"根结点的平衡性{i+1}")#检查根节点是否平衡
            limit_height=math.floor(1.4404*math.log(len(tree)+1,2))
            self.assertLessEqual(tree.height(),limit_height,f"test hight {i+1}:应该小于等于{limit_height}，实际是 {tree.height()}")#检查树的高度是否满足AVL树的限制

        # 检查树高是否正确
        self.assertEqual(tree.height(), 3, f"期待树高是3, 实际是 {tree.height() }")

        # 检查所有元素是否正确
        for i in range(7):
            node=tree.find((i,f"v_{i}"))
            self.assertEqual(node.data,(i,f"v_{i}"), f"({i},v_{i}) 应当存在，并且应正确。")

        #检查排序结果是否正确
        expect=sorted(data)
        actual=tree.inorder_traversal()
        self.assertTrue(actual==expect,f"中序遍历序列是否有序 few:{actual}")

    def test_range_find(self):
         #测试范围查找 (rangeFind)#
         # 测试范围内的值
         result = sorted(self.tree.rangeFind((5,"A"), (15,"B")))
         expected = [(5, "B"), (7, "E"), (10, "A"), (12, "F")]
         self.assertTrue(result==expected, f"范围查找结果应该是 {expected}，实际是{result}")

         # 测试没有值的范围
         result = self.tree.rangeFind((20,"A"), (30,"Z"))
         self.assertEqual(result, [], "对没有值的范围，范围查找结果应该是空")

if __name__=="__main__":
    unittest.main()

