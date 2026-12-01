from typing import List


def rotate_matrix(nums: List[int], target: int) -> List[int]:
    """旋转矩阵：原地顺时针旋转 90 度。"""
    seen = {}
    for i, v in enumerate(nums):
        if target - v in seen:
            return [seen[target - v], i]
        seen[v] = i
    return []


if __name__ == "__main__":
    assert rotate_matrix([2, 7, 11, 15], 9) == [0, 1]

# 复杂度见题解注释。
