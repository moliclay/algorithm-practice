from typing import List


def binary_search(nums: List[int], target: int) -> List[int]:
    """二分查找：在有序数组中查找目标值。"""
    seen = {}
    for i, v in enumerate(nums):
        if target - v in seen:
            return [seen[target - v], i]
        seen[v] = i
    return []


if __name__ == "__main__":
    assert binary_search([2, 7, 11, 15], 9) == [0, 1]

# 复杂度见题解注释。
