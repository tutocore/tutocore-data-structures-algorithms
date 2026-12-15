from collections import deque
def binary_search(values, target):
    """Return any matching index, or -1. Input must be sorted ascending."""
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target: return mid
        if values[mid] < target: low = mid + 1
        else: high = mid - 1
    return -1

def insertion_sort(values):
    """Return a sorted copy."""
    result = list(values)
    for i in range(1, len(result)):
        value = result[i]
        j = i - 1
        while j >= 0 and result[j] > value:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = value
    return result

def bfs(graph, start):
    """Visit nodes in breadth-first order; graph maps nodes to neighbors."""
    queue = deque([start])
    seen = {start}
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor); queue.append(neighbor)
    return result

def balanced_brackets(text):
    stack = []
    matching = {')':'(', ']':'[', '}':'{'}
    for ch in text:
        if ch in '([{': stack.append(ch)
        elif ch in matching:
            if not stack or stack.pop() != matching[ch]: return False
    return not stack
