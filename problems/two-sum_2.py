from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """两数之和：给定数组和目标值，返回和为目标的两个下标。"""
    seen = {}
    for i, v in enumerate(nums):
        if target - v in seen:
            return [seen[target - v], i]
        seen[v] = i
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
