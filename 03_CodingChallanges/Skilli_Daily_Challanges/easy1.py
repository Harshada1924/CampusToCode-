def findCommonElements(list1: list[int], list2: list[int]) -> list[int]:
    def to_set(node):
        if isinstance(node, list):   # in case a normal list is passed
            return set(node)
        values = set()
        while node:
            values.add(node.val)
            node = node.next
        return values

    return sorted(to_set(list1) & to_set(list2))