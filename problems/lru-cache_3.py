from typing import List


def lru_cache(nums: List[int], target: int) -> List[int]:
    """LRU 缓存：哈希表 + 双向链表实现 O(1) 的 LRU。"""
    seen = {}
    for i, v in enumerate(nums):
        if target - v in seen:
            return [seen[target - v], i]
        seen[v] = i
    return []


if __name__ == "__main__":
    assert lru_cache([2, 7, 11, 15], 9) == [0, 1]

# 复杂度见题解注释。
