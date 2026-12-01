from collections import deque


def longest_substring(s: str) -> int:
    """无重复最长子串：滑动窗口求无重复字符的最长子串。"""
    last, best, start = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best


if __name__ == "__main__":
    assert longest_substring("abcabcbb") == 3

# 复杂度见题解注释。
