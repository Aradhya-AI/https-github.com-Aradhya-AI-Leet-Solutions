class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        from collections import defaultdict
        import heapq

        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px, py = find(x), find(y)
            if px != py:
                parent[px] = py

        for a, b in pairs:
            union(a, b)

        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(s[i])

        for chars in groups.values():
            chars.sort(reverse=True)

        result = []

        for i in range(n):
            result.append(groups[find(i)].pop())

        return "".join(result)