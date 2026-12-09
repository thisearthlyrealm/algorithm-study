# 本文件旨在测试基于双向循环链表实现的字典类ulldict。
# 学习测试字典的增删改查等核心功能，以确保其正确性和可靠性。
# 作者：郭艳(guoyan49@cug.edu.cn)
# 日期：2025-10-22

import unittest
from ulldict import ulldict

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

        # 测试更新键值对、__getitem__方法
        self.dict["apple"] = "red fruit"
        self.assertEqual(self.dict["apple"], "red fruit")

        # 测试删除键值对、__getitem__方法
        self.assertEqual(self.dict.pop("carrot"), "vegetable")
        self.assertRaises(KeyError, lambda: self.dict["carrot"]) # 查找不存在的键
        self.assertRaises(KeyError, lambda: self.dict.pop("carrot")) # 删除不存在的键

        # 测试 get 方法
        self.assertEqual(self.dict.get("apple", "not found"), "red fruit")
        self.assertEqual(self.dict.get("carrot", "not found"), "not found")# 查找不存在的键

        # 测试 __contain__ 方法
        self.assertEqual("apple" in (self.dict), True)
        self.assertEqual("carrot" not in (self.dict), True)# 查找不存在的键

        # 测试 update 方法
        self.dict.update({})
        self.assertTrue(dict(self.dict) =={"apple":"red fruit"})

        # 测试 __eq__ 方法
        self.assertFalse(self.dict == self.dict2)
        self.dict2["apple"]="red fruit"
        self.assertTrue(self.dict == self.dict2)

        # 测试字典大小
        self.assertEqual(len(self.dict), 1)

        # 测试清空字典、迭代功能等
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
        """# 1. 测试 __setitem__ 方法
        print("测试 __setitem__ 方法...")
        self.dict.tested_methods.append('__setitem__')
        self.dict["name"] = "Alice"
        self.dict["age"] = 25
        self.assertEqual(len(self.dict), 2)
        self.assertEqual(self.dict["name"], "Alice")
        self.assertEqual(self.dict["age"], 25)
        self.dict["name"] = "Bob"  # 更新已存在的键
        self.assertEqual(self.dict["name"], "Bob")  # 值应该被更新
        self.assertEqual(len(self.dict), 2)  # 大小不应该改变
        self.dict[""] = "empty key"
        self.assertEqual(self.dict[""], "empty key")
        self.dict[123] = "number key"
        self.assertEqual(self.dict[123], "number key")
        print("测试 __getitem__ 方法...")
        self.dict.tested_methods.append('__getitem__')
        self.assertEqual(self.dict["name"], "Bob")
        self.assertEqual(self.dict["age"], 25)
        with self.assertRaises(KeyError):
            _ = self.dict["nonexistent"]
        empty_dict = ulldict()
        with self.assertRaises(KeyError):
            _ = empty_dict["any_key"]
        print("测试 pop 方法...")
        self.dict.tested_methods.append('pop')
        popped_value = self.dict.pop("name")
        self.assertEqual(popped_value, "Bob")
        self.assertEqual(len(self.dict), 3)  # 原来有4个，删除了1个
        with self.assertRaises(KeyError):
            _ = self.dict["name"]
        default_value = self.dict.pop("nonexistent_key", "default")
        self.assertEqual(default_value, "default")
        with self.assertRaises(KeyError):
            self.dict.pop("another_nonexistent")
        initial_size = len(self.dict)
        popped_age = self.dict.pop("age")
        self.assertEqual(popped_age, 25)
        self.assertEqual(len(self.dict), initial_size - 1)  # 大小应该减少1
        self.assertEqual(self.dict[""], "empty key")
        self.assertEqual(self.dict[123], "number key")    
        print("所有测试通过！")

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
