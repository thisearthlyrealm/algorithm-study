# 本文件旨在测试基于链地址法解决冲突的哈希表实现的字典类hashdict。
# 作者：郭艳(guoyan49@cug.edu.cn)
# 日期：2025-10-22

import unittest
import random
import string
import math

from hashdict import hashdict

class TestULLMap(unittest.TestCase):
    """测试示例的功能覆盖：
    1.哈希函数映射性能测试：验证_hash_function是否将键映射到合法范围、哈希值的分布是否均匀、多次计算同一键的哈希值是否始终一致。
    2.扩容逻辑测试：触发字典扩容操作，验证_resize是否使容量按照预期倍增、所有键值对在扩容后是否仍然正确且可访问。
    3.大规模数据操作测试：使用大量数据触发多次扩容操作，测试 _resize 和 _hash_function 的正确性和性能。检查容量是否正确倍增、键是否映射到合法范围、键值对在多次扩容后是否正确、哈希值是否与新的容量匹配。
    4.字典的基本操作测试：
       (a)增删改查/迭代/更新功能：验证 __setitem__, __getitem__, get, pop, clear,__contains__, __eq__, items、keys、values、update 方法的正确性。
       (b)字典属性验证：测试 __bool__、size、__len__ 的行为。
       (c)边界情况测试：如清空字典后检查行为是否正常，操作空字典时的返回值或异常是否符合预期。"""

    #每个测试方法都会在执行之前和之后调用 setUp() 和 tearDown()，以确保每个测试用例都是独立的，并且环境被清理。
    def setUp(self):
        """在每个测试方法运行之前自动调用，用于设置测试环境：在每个测试之前初始化两个新的 hashdict，避免测试间状态污染。"""
        self.dict = hashdict(capacity=1, load_factor=1.5)
        self.unittested_methods= [] # 记录测试用例。清空 unittested_methods 列表，以便独立记录每个测试用例。
        self.dict.tested_methods = []  # 记录测试用例中调用的方法。清空 tested_methods 列表，以便每个测试用例都能独立记录测试过程中调用的方法。
        self.dict2 = hashdict(capacity=10, load_factor=2.0)
        self.dict2.tested_methods = []

    def test_hash_function(self):
        # 测试基本功能：键映射到合法范围
        keys = range(100)  # 模拟 100 个键
        for key in keys:
            bucket = self.dict2._hash_function(key)
            self.assertTrue(0 <= bucket < self.dict2._capacity, f"键 {key} 的哈希值: {bucket} 是否超出范围")

        # 计算每个键的哈希值（或桶号）
        buckets = [self.dict2._hash_function(key) for key in keys]

        # 统计每个桶的使用情况
        bucket_counts = {i: buckets.count(i) for i in range(self.dict2._capacity)}

        # 理想情况下，每个桶的平均数量
        mean = len(keys) / self.dict2._capacity

        # 计算偏差和标准差
        deviations = [abs(count - mean) for count in bucket_counts.values()]
        std_dev = math.sqrt(sum((count - mean) ** 2 for count in bucket_counts.values()) / self.dict2._capacity)

        # 设置阈值（经验阈值 + 标准差比例）
        k = 1.5  # 经验比例
        threshold = mean + k * std_dev

        # 1、检查是否有桶的偏差远超均值
        max_deviation = max(deviations)
        self.assertEqual(max_deviation<=threshold,True,"Test hash uniformity")#偏差远超均值

        # 2、检查分布均匀性
        self.assertEqual(std_dev / mean < 0.2,True,"Test hash uniformity")#标准差占均值的比例较小

        # 3、测试一致性
        for _ in range(100):
            random_int=random.randint(10,20)
            random_key= ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(random_int))#从给定的字符集 string.ascii_letters + string.digits 中随机选择一个字符。重复执行random_int次，最终生成一个包含 random_int 个字符的字符串。
            bucket1 = self.dict2._hash_function(random_key)
            bucket2 = self.dict2._hash_function(random_key)
            self.assertTrue(bucket1 == bucket2, f"键 {key} 两次计算的哈希值的一致性: {bucket1} vs {bucket2}")

    def test_resize(self):
        # 插入元素，触发扩容
        for i in range(21):  # 超过 10 * 2.0 = 20 时触发扩容
            self.dict2[i] = f"v_{i}"

        # 检查容量是否翻倍
        self.assertTrue(self.dict2._capacity == 20, f"期待容量是20, 实际是 {self.dict2._capacity}")

        # 检查所有键值对是否正确
        for i in range(21):
            self.assertTrue(self.dict2[i] == f"v_{i}", f"键 {i} 应当存在，并且其值应正确。扩容后它的存在性 或者 其对应值的正确性")

    def test_resize_and_hashfunction(self):
        # 进行更全面的测试：对大量数据的操作，将resize和_hash_function结合，测试正确性、性能和稳定性。#
        # 插入大量元素，触发多次扩容
        num_elements = 50
        original_capacity=self.dict._capacity
        load_factor=self.dict._load_factor
        for i in range(num_elements):
            self.dict[i] = f"v_{i}"

        # 检查扩容后容量是否正确增长
        expected_capacity = original_capacity
        while expected_capacity * load_factor < num_elements:
            expected_capacity *= 2
        self.assertTrue(self.dict._capacity == expected_capacity, f"期待容量是 {expected_capacity}, 但是 {self.dict._capacity}")

        # 检查扩容后键值对是否正确
        for i in range(num_elements):
            self.assertTrue(self.dict[i] == f"v_{i}", f"键 {i} 不存在 或者在扩容后值不正确")

        # 检查哈希值是否符合扩容后的容量
        for key in range(num_elements):
            bucket = self.dict._hash_function(key)
            self.assertTrue(0 <= bucket < self.dict._capacity, f"键 {key} 的哈希值: {bucket} 超出范围")

    def test_basic_operations(self):
        # 字典的基本操作测试。#
        self.assertEqual(not self.dict, True, "test __bool__")
        self.assertEqual(len(self.dict), 0,"test len")

        # 测试插入键值对
        self.dict["apple"] = "fruit"
        self.dict["carrot"] = "vegetable"
        self.assertEqual(self.dict["apple"], "fruit", "test __setitem__")
        self.assertEqual(self.dict["carrot"], "vegetable", "test __setitem__")
        self.assertEqual(not self.dict, False,"test __bool__")
        self.assertEqual(len(self.dict), 2,"test size")
        self.assertEqual(sorted(list(self.dict.items())), sorted([("apple","fruit"),("carrot","vegetable")]),"test items")
        self.assertEqual(sorted(list(self.dict.keys())), sorted(["apple","carrot"]),"test keys")
        self.assertEqual(sorted(list(self.dict.values())), sorted(["fruit","vegetable"]),"test values")

        # 测试更新键值对
        self.dict["apple"] = "red fruit"
        self.assertEqual(self.dict["apple"], "red fruit", "test __setitem__")

        # 测试删除键值对
        self.assertEqual(self.dict.pop("carrot"), "vegetable", "test pop")
        self.assertRaises(KeyError, lambda: self.dict["carrot"])

        # 测试 get 方法
        self.assertEqual(self.dict.get("apple", "not found"), "red fruit", "test get")
        self.assertEqual(self.dict.get("carrot", "not found"), "not found", "test get Key-value pair that does not exist")
        self.assertRaises(KeyError, lambda: self.dict.pop("carrot")) # 删除不存在的键

        # 测试 in 方法
        self.assertEqual("apple" in (self.dict), True,"test __eq__")
        self.assertEqual("carrot" not in (self.dict), True,"test __eq__")# 查找不存在的键

        # 测试 update 方法
        self.dict.update({})
        self.assertEqual(dict(self.dict) == {"apple":"red fruit"},True,"test update")

        # 测试 __eq__ 方法
        self.assertEqual(self.dict == self.dict2,False,"test __eq__")
        self.dict2["apple"]="red fruit"
        self.assertEqual(self.dict == self.dict2,True,"test __eq__")

        # 测试字典大小
        self.assertEqual(len(self.dict), 1, "test len")

        # 测试清空字典
        self.dict.clear()
        self.assertEqual(not self.dict,True,"test clear")
        self.assertEqual(len(self.dict), 0,"test clear")
        self.assertRaises(KeyError, lambda: self.dict["carrot"]) # 查找不存在的键
        self.assertEqual(self.dict.get("carrot", "not found"), "not found","test get")# 查找不存在的键
        self.assertEqual("carrot" not in (self.dict), True,"test __contains__")# 查找不存在的键
        self.assertRaises(KeyError, lambda: self.dict.pop("carrot")) # 删除不存在的键
        self.assertTrue(dict(self.dict) =={},"test __eq__")
        self.assertEqual(list(self.dict.items()), [],"test items")
        self.assertEqual(list(self.dict.keys()), [],"test keys")
        self.assertEqual(list(self.dict.values()),[],"test values")

    def test_yoursJob(self):
        """
        学生任务：增加边界条件测试（如空字典、重复键、键是None、值是None）。
        1. 测试 __setitem__ 方法是否正确插入键值对以及扩容。
        2. 测试 __getitem__ 方法是否可以根据键返回正确值或异常反应符合预期。
        3. 测试 pop 方法删除键值对后字典状态是否正常。
        """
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
        empty_dict = hashdict()
        with self.assertRaises(KeyError):
            _ = empty_dict["any_key"]# 3. 测试 pop 方法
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
            print(f"测试用例名： {', '.join(self.unittested_methods )}")
            print(f"这个测试用例中调用了： {', '.join(self.dict.tested_methods)}")

            required = ['_hash_function', '_find_bucket', '__getitem__', '__setitem__', '_resize', 'pop']  # 需要测试的方法
            tested = list(set(self.dict.tested_methods))  # 去重并生成调用方法列表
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