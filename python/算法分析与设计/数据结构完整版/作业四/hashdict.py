# 本实验旨在了解和练习基于链地址法解决冲突的哈希字典的实现
# 包括设计一个随机性能好的哈希函数、链地址法解决冲突、哈希表的扩容和再散列、支持标准的python dict接口。
# 作者：郭艳(guoyan49@cug.edu.cn)
# 日期：2024-12-8

from linkedlist import LinkedList
class hashdict:
    """链地址法解决冲突，支持动态扩容的散列表"""
    def __init__(self, capacity=8, load_factor=2.0, other=None):
        # 初始化一个空的 hashdict，如果提供了其他字典或可迭代对象，将其内容添加到 hashdict 中。#
        # 桶（链表）的个数
        self._capacity = capacity
        # 负载因子
        self._load_factor = load_factor
        # 装着所有链表
        self._buckets = [LinkedList() for _ in range(capacity)]
        # 当前的元素个数
        self._size = 0

        if other:
            self.update(other)

    
    def _hash_function(self, key, capacity=None) -> int:
        """实现一个简易且随机性较好的哈希函数。输入key和capacity，返回[0..capacity-1]范围内的整数，
        表示该 key 应存储的桶号（链表索引）。如果 capacity 为 None，则默认为当前字典的容量 (self._capacity)。
        此函数应确保哈希值均匀分布，并在处理不同键时具备较高的随机性，从而减小冲突的可能性。"""
        if capacity is None:
            capacity=self._capacity
        return hash(key)%capacity
        pass

    
    def _find_bucket(self, key):
        """根据 key 的哈希值计算桶号，返回存储该 key 的链表（即对应的桶）"""
        bucket_index=self._hash_function(key)
        return self._buckets[bucket_index]
        pass

    
    def __getitem__(self, key):
        """返回self[key]：如果字典中存在 key，返回其对应的值；如果不存在，抛出KeyError。"""
        bucket = self._find_bucket(key)
        node = bucket.find(key)
        if node:
            return node.value
        raise KeyError(key)

    def get(self, key, defaultvalue=None):
        # 返回self[key]：如果字典中 key 存在，返回其对应的值；如果key不存在，且defaultvalue不为None，返回defaultvalue。如果defaultvalue为None，则抛出KeyError。#
        try:
            return self[key]
        except KeyError:
            if defaultvalue is None:
                raise KeyError(f"Key {key}  not found in dict:{self}")
            else:
                return defaultvalue

    
    def __setitem__(self, key, value):
        """插入或更新键值对：如果字典中已存在key，则更新 self[key] 的值为 value；
        如果 key 不存在，则插入一个新的键值对到对应的桶中。
        如果字典存储的键值对数量超过 self._capacity * self._load_factor 时，
        调用_resize()扩充桶数量并重新散列键值对到新的桶中。"""
        bucket = self._find_bucket(key)
        node = bucket.find(key)
        if node:
            node.value = value
        else:
            bucket.add(key, value)
            self._size += 1
            if self._size > self._capacity * self._load_factor:
                self._resize()
        pass

    
    def _resize(self):
        """当负载元素数量过多，则扩容并重新散列"""
        new_capacity = self._capacity * 2
        new_buckets = [LinkedList() for _ in range(new_capacity)]
        # 重新散列所有现有的键值对
        for bucket in self._buckets:
            for key, value in bucket.items():
                new_index = self._hash_function(key, new_capacity)
                new_buckets[new_index].add(key, value)
        self._buckets = new_buckets
        self._capacity = new_capacity
        pass

    
    def pop(self, key, defaultvalue=None):
        """删除与指定 key 关联的键值对，并返回其对应的值。如果 key 存在，
        删除与 key 关联的键值对，并返回key对应的值。如果key不存在，如果defaultvalue不为None，
        则返回defaultvalue，否则如果defaultvalue为None，则抛出KeyError。"""
        bucket = self._find_bucket(key)
        node=bucket.find(key)
        if node:
            value = node.value
            bucket.remove(key)
            self._size -= 1
            return value
        elif defaultvalue is not None:
            return defaultvalue
        else:
            raise KeyError(key)
        pass

    def __delitem__(self, key):
        # 支持 del table[key] 语法：删除键值对。#
        self.pop(key)

    def clear(self):
        # 清空字典。#
        for bucket in self._buckets:
            bucket.clear()
        self._size=0

    def keys(self):
       # 返回所有的键。#
        pass # 将每一个key值，通过 yield value 逐次生成
        for bucket in self._buckets:
            yield from bucket.keys()

    def values(self):
        # 返回所有的值。#
        pass # 将每一个value值，通过 yield value 逐次生成
        for bucket in self._buckets:
            yield from bucket.values()

    def items(self):
        # 返回所有的键值对。#
        pass # 将每一对key-value值，通过 yield key, value 逐次生成
        for bucket in self._buckets:
            for key, value in bucket.items():
                yield key, value

    def __iter__(self):
        # 遍历所有的键。#
        return iter(self.keys())

    def size(self):
        # 返回字典的大小。#
        return self._size

    def __len__(self):
        # 支持 len(table) 语法。返回字典大小。#
        return self.size()

    def __bool__(self):
        # 判断是否为空字典。#
        return not self._size == 0

    def __contains__(self, key):
        # 支持 key in table 语法：检查键是否存在。#
        try:
            self.get(key)
            return True
        except KeyError:
            return False

    def __eq__(self, other):
        # 判断两个字典是否相等。#
        # 检查其他对象是否为 hashdict 实例
        if not isinstance(other, hashdict):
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
        # 更新当前字典，添加另一个可迭代对象的键值对。#
        if hasattr(other, "items"):  # 如果 `other` 是字典类型或映射类型的对象
            for key, value in other.items():
                self[key] = value
        else:  # 如果 `other` 是普通的键值对迭代器
            for key, value in other:
                self[key] = value

    def copy(self, other):
        # 字典的浅拷贝：清空当前字典，并拷贝另一个字典的内容。#
        self.clear()
        self.update(other)

    def __str__(self):
        # 返回字典的字符串表示。#
        bucket_strs = [f"Bucket {i}: {bucket}" for i, bucket in enumerate(self._buckets) if bucket.size() > 0]
        return '{' +"\n".join(bucket_strs) + '}' + f'size: {self.size()}'

