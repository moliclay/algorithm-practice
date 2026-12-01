from collections import deque


def min_window(s: str) -> int:
    """最小覆盖子串：滑动窗口求覆盖目标串的最短子串。"""
    last, best, start = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best


if __name__ == "__main__":
    assert min_window("abcabcbb") == 3

# 复杂度见题解注释。
