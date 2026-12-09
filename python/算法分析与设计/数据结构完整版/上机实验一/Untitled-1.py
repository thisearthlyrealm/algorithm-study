class Node :
    # 双向链表的结点，用于存储键值对。包含前后指针。
    def __init__(self, key, value) -> None:
        self.key=key # 结点的键
        self.value=value # 结点的值
        self.next= None # 指向下一个结点
        self.prior= None # 指向前一个结点

    def __str__(self) -> str:
        #结点的字符串表示，用于调试。
        return f"{self.key}: {self.value}"

class LinkedList:
    # 支持键值对存储的双向循环链表，带头结点和表长缓存。
    def __init__(self):
        # 创建头结点，简化操作逻辑（例如空链表时的边界处理）。头结点不存储实际数据。
        self._head = Node(None, None)
        self._head.next = self._head
        self._head.prior = self._head
        self._size = 0 # 链表中的元素数量

    @track_method_call
    def find(self, key):
        """ 查找指定键的结点。如果存在，返回结点；否则返回 None"""
        if not self._head:
            return None
        current=self._head.next
        while current != self._head: 
            if current.key==key:
                return current
            current=current.next
        return None


    @track_method_call
    def add(self, key, value):
        """ 添加一个新的键值对到链表的头部。如果键已存在，则更新值。"""
        node=self.find(key)
        if node:
            node.value=value
            return
        new_node=Node(key,value)
        first_node = self._head.next
        new_node.next = first_node
        new_node.prior = self._head
        first_node.prior = new_node
        self._head.next = new_node
        self._size+=1

    @track_method_call
    def remove(self, key):
        """ 删除指定键的结点，返回对应的值。如果键不存在，返回None。"""
        node=self.find(key)
        if not node:
            return None
        value=node.value
        node.prior.next = node.next
        node.next.prior = node.prior
        self._size-=1
        return value


    @track_method_call
    def items(self):
        """ 返回链表中所有键值对，按插入顺序依次遍历。"""
        # 注意：为了确保 Skulpt 环境能正确地追踪方法调用，请不要使用生成器（yield）。相反，应该直接通过显式的列表返回所有元素。这样可以确保每次调用 items() 时，都会触发
        items_list=[]
        if not self._head or self._head.next == self._head:
            return items_list
        current=self._head.next
        while current != self._head:
            key=current.key
            value=current.value
            items_list.append((key,value))
            current=current.next
        return items_list


    def keys(self):
        #返回链表中所有键的生成器。
        for key, _ in self.items():
            yield key

    def values(self):
        #返回链表中所有值的生成器。
        for _, value in self.items():
            yield value

    @track_method_call
    def clear(self):
        """ 释放所有元素结点的引用，保留头结点。"""        
        self._head.next=self._head
        self._head.prior=self._head
        self._size=0


    def destroy(self):
        # 销毁整个链表，包括头结点。

        # 清空链表中的所有元素节点
        self.clear()

        # 断开头结点的自引用，解除循环引用，释放头结点
        if self._head:
            self._head.prior=self._head.next=None
            self._head=None
        self._size=0

    def __iter__(self):
        #实现链表的迭代器，默认迭代键。
        return iter(self.keys())

    def size(self):
        #返回链表的大小#
        return self._size

    def __len__(self):
        #返回链表的元素数量。#
        return self.size()

    def is_empty(self):
        #判断链表是否为空#
        return self.size() == 0

    def __bool__(self):
        #链表的布尔值。非空返回 True，空链表返回 False。
        return not self.is_empty()

    def __str__(self):
        #链表的字符串表示，用于调试。#
        return '[' +" ".join(f"{k}:{v}" for k, v in self.items())+ f'], size: {self.size()}'


import unittest

class TestLinkedList(unittest.TestCase):

    # 测试范例覆盖的功能
    # 1.增删改查：验证 add, find, remove 方法的正确性。
    # 2.生成器功能：确保 items, keys, values 返回预期值。
    # 3.链表属性：测试 is_empty 和 size 的行为。
    # 4.边界情况：如清空链表和空链表操作。
    # 5.迭代功能：验证链表的迭代能力是否按照插入顺序返回键。

    def setUp(self):
        # 初始化链表。在每个测试之前初始化一个新的 LinkedList，避免测试间状态污染。同时消除了每个测试中的冗余初始化。
        self.linked_list = LinkedList()
        self.unittested_methods= []
        self.linked_list.tested_methods = []  # 清空 tested_methods 列表，以便每个测试用例都能独立记录测试过程中调用的方法。

    def test_add_and_find(self):
        #测试添加和查找功能
        self.linked_list.add("a", 1)
        self.linked_list.add("b", 2)
        self.linked_list.add("c", 3)

        # 按照插入顺序查找
        self.assertEqual(self.linked_list.find("a").value, 1)
        self.assertEqual(self.linked_list.find("b").value, 2)
        self.assertEqual(self.linked_list.find("c").value, 3)

        # 查找不存在的键
        self.assertIsNone(self.linked_list.find("z"))

    def test_remove(self):
        #测试删除功能
        self.linked_list.add("a", 1)
        self.linked_list.add("b", 2)
        self.linked_list.add("c", 3)

        # 删除存在的键
        self.assertEqual(self.linked_list.remove("b"), 2)
        self.assertIsNone(self.linked_list.find("b"))

        # 删除不存在的键
        self.assertIsNone(self.linked_list.remove("z"))

    def test_items_keys_values(self):
        #测试 items, keys 和 values 方法
        self.linked_list.add("a", 1)
        self.linked_list.add("b", 2)
        self.linked_list.add("c", 3)

        self.assertEqual(list(self.linked_list.items()), [("c", 3), ("b", 2), ("a", 1)])
        self.assertEqual(list(self.linked_list.keys()), ["c", "b", "a"])
        self.assertEqual(list(self.linked_list.values()), [3, 2, 1])

    def test_is_empty_and_size(self):
        #测试是否为空和大小
        self.assertTrue(self.linked_list.is_empty())
        self.assertEqual(len(self.linked_list), 0)

        self.linked_list.add("a", 1)
        self.assertFalse(self.linked_list.is_empty())
        self.assertEqual(len(self.linked_list), 1)

    def test_clear(self):
        #测试清空功能
        self.linked_list.add("a", 1)
        self.linked_list.add("b", 2)
        self.linked_list.add("c", 3)

        self.linked_list.clear()
        self.assertTrue(self.linked_list.is_empty())
        self.assertEqual(len(self.linked_list), 0)

        self.linked_list.destroy()
        self.assertEqual(self.linked_list._head, None)

    def test_iteration(self):
        #测试迭代功能
        self.linked_list.add("x", 10)
        self.linked_list.add("y", 20)
        self.linked_list.add("z", 30)

        keys = list(iter(self.linked_list))
        self.assertEqual(keys, ["z", "y", "x"])

    @record_test_method
    def test_yoursJob(self):
        """
        学生任务：增加边界条件测试（如空链表、重复键）。
        1. 测试 add 方法是否正确插入键值对。
        2. 测试 find 方法是否可以找到正确结点。
        3. 测试 remove 方法删除节点后链表状态是否正常。
        4. 测试 item 方法是否返回所有键值对。
        5. 测试 clear 方法是否清除所有元素节点后链表状态是否正常。
        """

    def tearDown(self):
        # 在每个测试方法执行完成后被自动调用,通常用于清理环境。此处用来在测试结束后输出已测试方法和统计测试覆盖率。
        if (self.unittested_methods==['test_yoursJob']):
            print(f"Tested methods: {', '.join(self.unittested_methods )}")
            print(f"Tested methods in this test case: {', '.join(self.linked_list.tested_methods)}")

            required = ['add', 'find', 'remove', 'items', 'clear']  # 需要测试的方法
            tested = list(set(self.linked_list.tested_methods))  # 去重并生成测试方法列表
            missing_methods = [method for method in required if method not in tested]

            percentage= len(tested)/len(required)# 计算测试覆盖率
            print(f"测试覆盖率: {percentage:.2%}")

            if missing_methods:# 分析哪些必需的方法未被测试
                print(f"缺失的方法: {', '.join(missing_methods)}")
            else:
                print("所有必需的方法都已被测试！")
if __name__ == "__main__":
    unittest.main()




