from collections import deque


def valid_parentheses(s: str) -> int:
    """有效括号：判断括号字符串是否合法闭合。"""
    last, best, start = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start:
            start = last[ch] + 1
        last[ch] = i
        best = max(best, i - start + 1)
    return best


if __name__ == "__main__":
    assert valid_parentheses("abcabcbb") == 3
