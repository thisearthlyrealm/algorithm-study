# 本文件旨在了解和练习二叉树的遍历、二叉搜索树的查找和范围查找、平衡二叉搜索树的插入和删除。
# 作者：郭艳(guoyan49@cug.edu.cn)
# 日期：2025-10-30

class TreeNode:
    """二叉树的结点类型"""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 1 # 结点的初始高度为1
        # 你可以添加需要的二叉树属性

    def __str__(self) -> str:
        #节点的字符串表示，用于输出。
        return f"{self.data}"

    def __repr__(self) -> str:
        #节点的字符串表示，用于调试。
        return f"{self.data}"

class MyBST:
    """平衡二叉搜索树（不含头节点）"""
    def __init__(self, data = None, other:TreeNode = None):
        # 初始化一棵平衡二叉搜索树：通过传入 other 参数，直接将现有的树节点作为根节点；或当 data 和 other 都为 None 时，创建一个空树；或通过传入 data 参数创建一个新的节点为根节点。
        if data is None:
            if other:
                self._root = other  # 分支1
            else:
                self._root = None # 分支2
        else:
            self._root = TreeNode(data) # 分支3

    def node_height(self,node):
        #返回节点高度
        if node is None:
            return 0
        return node.height       
    
    def height(self):
        """返回二叉树的高度。请完成。"""
        return self.node_height(self._root)

    def isBST(self):
        """判断是否是二叉搜索树。请完成。"""
        def _isBST(node,min_zhi,max_zhi):
            if node is None:
                return True
            if min_zhi is not None and node.data <= min_zhi:
                return False
            if max_zhi is not None and node.data >= max_zhi:
                return False
            return (_isBST(node.left, min_zhi, node.data) and 
                    _isBST(node.right, node.data, max_zhi))
        
        return _isBST(self._root, None, None)
    
    def balance_factor(self, node): 
        if node is None:
            return 0
        return self.node_height(node.left) - self.node_height(node.right)
    
    def height_banlance_add(self, item, compare_func=None):
        def _height_banlance_add(node, item):
            if node is None:
                return TreeNode(item)
            if item < node.data:
                node.left = _height_banlance_add(node.left, item)
            elif item > node.data:  
                node.right = _height_banlance_add(node.right, item)
            else:
                return node  
            node.height = 1 + max(self.node_height(node.left), 
                            self.node_height(node.right))
            return self.rebalance(node)
        self._root = _height_banlance_add(self._root, item)
        return self._root
    
 

    def isBalanced(self):
        def _isBalanced(node):
            if node is None:
                return True, 0   
            left_balanced, left_height = _isBalanced(node.left)
            right_balanced, right_height = _isBalanced(node.right)
            if not left_balanced or not right_balanced:
                return False, 0
            
            current_balanced = abs(left_height - right_height) <= 1
            current_height = 1 + max(left_height, right_height)
            return current_balanced, current_height
        balanced, _ = _isBalanced(self._root)  # 正确的属性名
        return balanced  # 只返回布尔值
    
    
    def rotate_left(self,z):
        #左旋操作
        y = z.right
        T2 = y.left
        
        y.left = z
        z.right = T2
        
        z.height = 1 + max(self.node_height(z.left), self.node_height(z.right))
        y.height = 1 + max(self.node_height(y.left), self.node_height(y.right))
        
        return y
    
    def rotate_right(self,z):
        #右旋操作
        y = z.left
        T3 = y.right
        
        y.right = z
        z.left = T3
        
        z.height = 1 + max(self.node_height(z.left), self.node_height(z.right))
        y.height = 1 + max(self.node_height(y.left), self.node_height(y.right))
        
        return y
    
    def rebalance(self, node):
        balance = self.balance_factor(node)
        
        # Left Left Case
        if balance > 1 and self.balance_factor(node.left) >= 0:
            return self.rotate_right(node)
        
        # Left Right Case
        if balance > 1 and self.balance_factor(node.left) < 0:
            node.left = self.rotate_left(node.left)
            return self.rotate_right(node)
        
        # Right Right Case
        if balance < -1 and self.balance_factor(node.right) <= 0:
            return self.rotate_left(node)
        
        # Right Left Case
        if balance < -1 and self.balance_factor(node.right) > 0:
            node.right = self.rotate_right(node.right)
            return self.rotate_left(node)
        
        return node


    def rangeFind(self, lower, upper):
        """范围查找。请完成。"""
        def _rangefind(node, lower, upper):
            if not node:
                return []
            result = []
            if isinstance(node.data, tuple):
                node_key = node.data[0]
                lower_key = lower[0] if isinstance(lower, tuple) else lower
                upper_key = upper[0] if isinstance(upper, tuple) else upper
            else:
                node_key = node.data
                lower_key = lower
                upper_key = upper
            if lower_key<= node_key<upper_key:
                result.append(node.data)
            if node_key > lower_key:
                left_result = _rangefind(node.left, lower, upper)
                result.extend(left_result)
            if node_key < upper_key:
                right_result = _rangefind(node.right, lower, upper)
                result.extend(right_result)
            return result
        result = _rangefind(self._root, lower, upper)
        result.sort()
        return result

    def height_banlance_remove(self, item, compare_function=None):
        """删除指定元素数据的节点，返回被删的结点。如果元素不存在，返回None。请完成。"""
        def _find_min(node):
            while node.left is not None:
                node = node.left
            return node
        def _remove(node, item):
            if node is None:
                return None 
            if item < node.data:
                node.left = _remove(node.left, item)
            elif item > node.data:
                node.right = _remove(node.right, item)
            else:
                if node.left is None:  
                    return node.right
                elif node.right is None: 
                    return node.left
                else:
                    temp = _find_min(node.right)
                    node.data = temp.data
                    node.right = _remove(node.right, temp.data)
            if node is None: 
                return node
            node.height = 1 + max(self.node_height(node.left), 
                            self.node_height(node.right))
            return self.rebalance(node)
        
        removed_node = self.find(item) 
        self._root = _remove(self._root, item)
        return removed_node  


    def inorder_traversal(self):
        result = []
        
        def _inorder(node):
            if node is not None:
                _inorder(node.left)
                result.append(node.data)
                _inorder(node.right)
        
        _inorder(self._root)
        return result

    def preorder_traversal(self):
        result = []
        
        def _preorder(node):
            if node is not None:
                result.append(node.data)
                _preorder(node.left)
                _preorder(node.right)
        
        _preorder(self._root)
        return result

    def find(self, item, compare_func=None):
        """查找指定数据的节点。如果存在，返回节点；否则返回 None。请完成。"""
        def _find(node,item):
            if node is None:
                return None
            if item==node.data:
                return node
            if item<node.data:
                return _find(node.left,item)
            if item>node.data:
                return _find(node.right,item)
        return _find(self._root,item)

    def clear(self):
        # 清空树并释放所有元素节点的引用。#
        if self._root:
            self._root = None# 清空根节点

    def __iter__(self):
        # 实现树的迭代器，默认中序迭代。#
        # 中序递归遍历二叉树
        yield from self.inorder_traversal()

    def __len__(self):
        """返回树的元素数量。请完成。"""
        return len(self.inorder_traversal())

    def is_empty(self):
        #判断树是否为空。#
        return self._root == None

    def __bool__(self):
        #树的布尔值。非空返回 True，空树返回 False。#
        return not self.is_empty()

    def __str__(self):
        #树的字符串表示，中序遍历序列用于输出。#
        return '[' +" ".join(f"{item}" for item in self.inorder_traversal())+ f'], size: {len(self)}'

    def __repr__(self):
        #树的字符串表示，前序遍历序列用于调试。#
        return '[' +" ".join(f"{item}" for item in self.preorder_traversal())+ f'], size: {len(self)}'
