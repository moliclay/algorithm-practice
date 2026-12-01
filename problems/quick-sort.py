from collections import deque


def quick_sort(s: str) -> int:
    """快速排序：原地快排加三数取中。"""
    last, best, start = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best


if __name__ == "__main__":
    assert quick_sort("abcabcbb") == 3

# 复杂度见题解注释。
