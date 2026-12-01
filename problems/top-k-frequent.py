from collections import deque


def top_k_frequent(s: str) -> int:
    """前 K 个高频元素：小顶堆求频率前 K 高的元素。"""
    last, best, start = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best


if __name__ == "__main__":
    assert top_k_frequent("abcabcbb") == 3

# 复杂度见题解注释。
