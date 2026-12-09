# 本实验旨在了解和练习字典的简单实现（只使用一个未排序的双向循环链表）。
# 作者：郭艳(guoyan49@cug.edu.cn)
# 日期：2024-12-8

from linkedlist import LinkedList
class ulldict:
    """使用未排序的双向循环链表实现字典"""
    def __init__(self, other=None):
        """初始化一个空的 ulldict，如果提供了其他字典或可迭代对象，将其内容添加到 ulldict 中。"""
        self._bucket = LinkedList()
        if other is not None:
            self.update(other)

    
    def __setitem__(self, key, value):
        """插入或更新键值对：时间复杂度 O(n)"""
        self._bucket.add(key,value)
        pass

    def __getitem__(self, key):
        """通过 key 获取值：table[key]"""
        node=self._bucket.find(key)
        if node:
            return node.value
        else:
            raise KeyError(key)
        pass

    def get(self, key, default=None):
        # 安全返回self[key]：返回 key 对应的值，如果key不存在，返回 default。如果default是None，抛出KeyError。#
        try:
            return self[key]
        except KeyError:
            if default is None:
                raise KeyError(f"键 {key} 在字典中没有找到:{self}")
            else:
                return default

    
    def pop(self, key, default=None):
        """删除键值对：如果key不存在则返回default，或者抛出 KeyError"""
        node=self._bucket.find(key)
        if node:
            return self._bucket.remove(key)
        else:
            if default is None:
                raise KeyError(key)
            return default
        pass

    def __delitem__(self, key):
        # 支持 del table[key] 语法：删除键值对。#
        self.pop(key)

    def clear(self):
        #清空字典。#
        self._bucket.clear()

    def items(self):
        #返回所有键值对#
        return self._bucket.items()

    def keys(self):
        #返回所有键#
        return self._bucket.keys()

    def values(self):
        #返回所有值#
        return self._bucket.values()

    def __iter__(self):
        #支持迭代：返回键的迭代器。#
        return iter(self.keys())

    def size(self):
        #返回字典的大小#
        return self._bucket.size()

    def __len__(self):
        #支持 len(table) 语法。返回字典大小。#
        return self.size()

    def __bool__(self):
        #判断是否为空字典#
        return not self._bucket.is_empty()

    def __contains__(self, key):
        #支持 key in table 语法：检查键是否存在。#
        try:
            self.get(key)
            return True
        except KeyError:
            return False

    def __eq__(self, other):
        #判断两个字典是否相等。
        # 检查其他对象是否为 UllMap 实例
        if not isinstance(other, ulldict):
            return False
        # 比较两个字典的大小，如果大小不同则不相等
        if self.size() != other.size():
            return False
        # 比较每个键值对是否相同
        for key, value in self.items():
            if other.get(key) != value:
                return False
        return True

    def update(self, other):
        #更新当前字典，添加另一个可迭代对象的键值对。#
        if hasattr(other, "items"):  # 如果 `other` 是一个字典或映射类型的对象
            for key, value in other.items():
                self[key] = value
        else:  # 如果 `other` 是普通的键值对迭代器
            for key, value in other:
                self[key] = value

    def copy(self, other):
        #字典的浅拷贝：清空当前字典，并拷贝另一个字典的内容。#
        self.clear()
        self.update(other)

    def __str__(self):
        #返回字典的字符串表示。#
        _str = '{' +", ".join(f"{repr(k)}:{repr(v)}" for k, v in self.items())+ '},' +f'size: {self.size()}'
        return _str

import unittest

class TestULLDict(unittest.TestCase):

    # 测试示例覆盖的功能
    # 1.增删改查：验证 __setitem__, __getitem__, get, pop, clear,__contains__, __eq__ 方法的正确性。
    # 2.迭代器功能：确保 items、keys、values 返回预期值。
    # 3.字典属性：测试 __bool__、size、__len__ 的行为。
    # 4.测试 update 的行为。
    # 5.边界情况：如清空字典和空字典操作。"""

    # 每个测试方法都会在执行之前和之后调用 setUp() 和 tearDown()，以确保每个测试用例都是独立的，并且环境被清理。
    def setUp(self):
        # 在每个测试方法运行之前自动调用，用于设置测试环境：在每个测试之前初始化两个新的 ulldit，避免测试间状态污染。"""
        self.dict = ulldict()
        self.unittested_methods= []
        self.dict.tested_methods = []  # 清空 tested_methods 列表，以便每个测试用例都能独立记录测试过程中调用的方法。
        self.dict2 = ulldict()
        self.dict2.tested_methods = []

    def test_basic_operations(self):
        # 测试是否为空和大小
        self.assertTrue(not self.dict)
        self.assertEqual(len(self.dict), 0)

        # 测试插入键值对、__getitem__、items、keys和values方法
        self.dict["apple"] = "fruit"
        self.dict["carrot"] = "vegetable"
        self.assertEqual(self.dict["apple"], "fruit")
        self.assertEqual(self.dict["carrot"], "vegetable")
        self.assertTrue(self.dict)
        self.assertEqual(len(self.dict), 2)
        self.assertEqual(sorted(list(self.dict.items())), sorted([("apple","fruit"),("carrot","vegetable")]))
        self.assertEqual(sorted(list(self.dict.keys())), sorted(["apple","carrot"]))
        self.assertEqual(sorted(list(self.dict.values())), sorted(["fruit","vegetable"]))
        self.dict["apple"] = "red fruit"
        self.assertEqual(self.dict["apple"], "red fruit")
        self.assertEqual(self.dict.pop("carrot"), "vegetable")
        self.assertRaises(KeyError, lambda: self.dict["carrot"]) # 查找不存在的键
        self.assertRaises(KeyError, lambda: self.dict.pop("carrot")) # 删除不存在的键
        self.assertEqual(self.dict.get("apple", "not found"), "red fruit")
        self.assertEqual(self.dict.get("carrot", "not found"), "not found")# 查找不存在的键
        self.assertEqual("apple" in (self.dict), True)
        self.assertEqual("carrot" not in (self.dict), True)# 查找不存在的键
        self.dict.update({})
        self.assertTrue(dict(self.dict) =={"apple":"red fruit"})
        self.assertFalse(self.dict == self.dict2)
        self.dict2["apple"]="red fruit"
        self.assertTrue(self.dict == self.dict2)
        self.assertEqual(len(self.dict), 1)
        self.dict.clear()
        self.assertTrue(not self.dict)
        self.assertEqual(len(self.dict), 0)
        self.assertRaises(KeyError, lambda: self.dict["carrot"]) # 查找不存在的键
        self.assertEqual(self.dict.get("carrot", "不存在"), "不存在")# 查找不存在的键
        self.assertEqual("carrot" not in (self.dict), True)# 查找不存在的键
        self.assertRaises(KeyError, lambda: self.dict.pop("carrot")) # 删除不存在的键
        self.assertTrue(dict(self.dict) =={})
        self.assertEqual(list(self.dict.items()), [])
        self.assertEqual(list(self.dict.keys()), [])
        self.assertEqual(list(self.dict.values()),[])

    def test_yoursJob(self):
        """
        学生任务：增加边界条件测试（如空字典、重复键）。
        1. 测试 __setitem__ 方法是否正确插入键值对。
        2. 测试 __getitem__ 方法是否可以根据键找到正确值。
        3. 测试 pop 方法删除键值对后字典状态是否正常。
        """
        pass

    def tearDown(self):
        # 在每个测试方法执行完成后被自动调用,通常用于清理环境。此处用来在测试结束后输出已测试方法和统计测试覆盖率。
        if (self.unittested_methods==['test_yoursJob']):
            print(f"Tested methods: {', '.join(self.unittested_methods )}")
            print(f"Tested methods in this test case: {', '.join(self.dict.tested_methods)}")

            required = [ '__setitem__',  '__getitem__', 'pop']  # 需要测试的方法
            tested = list(set(self.dict.tested_methods))  # 去重并生成测试方法列表
            missing_methods = [method for method in required if method not in tested]
            # 计算测试覆盖率
            percentage= len(tested)/len(required)
            print(f"测试覆盖率: {percentage:.2%}")
            # 分析哪些必需的方法未被测试
            if missing_methods:
                print(f"缺失的方法: {', '.join(missing_methods)}")
            else:
                print("所有必需的方法都已被测试！")

if __name__ == "__main__":
    unittest.main()
