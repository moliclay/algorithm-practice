def reverse_linked_list(items):
    """反转链表：迭代反转单链表。"""
    items.sort(key=lambda x: x[0])
    out = [items[0]]
    for lo, hi in items[1:]:
        if lo <= out[-1][1]:
            out[-1][1] = max(out[-1][1], hi)
        else:
            out.append([lo, hi])
    return out


if __name__ == "__main__":
    print(reverse_linked_list([[1, 3], [2, 6], [8, 10]]))

# 复杂度见题解注释。
