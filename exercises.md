# Analyze and extend
| Algorithm | Time (worst case) | Extra space |
| --- | --- | --- |
| Binary search | O(log n) | O(1) |
| Insertion sort returning a copy | O(n²) | O(n) |
| BFS | O(V + E) for visited nodes and adjacency-list edges | O(V) |
| Bracket matching | O(n) | O(n) |

These classifications assume constant-time list indexing and average-case hash set operations.

1. Implement first-occurrence binary search for duplicates.
2. Add a stack class backed by a list; handle empty pop explicitly.
3. Implement queue operations with collections.deque.
4. Add distances to BFS and test a cycle.
5. Compare the sort implementation with sorted() on random small inputs.
