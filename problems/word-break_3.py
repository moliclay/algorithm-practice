def word_break(items):
    """单词拆分：动态规划判断字符串能否被词典拼出。"""
    items.sort(key=lambda x: x[0])
    out = [items[0]]
    for lo, hi in items[1:]:
        if lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out


if __name__ == "__main__":
    print(word_break([[1, 3], [2, 6], [8, 10]]))
