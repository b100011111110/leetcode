from collections import defaultdict

class Solution:
    def reachableNodes(self, n: int, edges: list[list[int]], restricted: list[int]) -> int:
        dct = defaultdict(list)
        c = 0
        for i in edges:
            dct[i[0]].append(i[1])
            dct[i[1]].append(i[0])
        def traverse(root,tree,restricted,visited):
            nonlocal c
            if root in restricted or root in visited:
                return
            visited.add(root)
            c += 1
            for i in dct[root]:
                traverse(i,tree,restricted,visited)
        traverse(0,dct,restricted,set())
        return c

print(Solution().reachableNodes(7,[[0,1],[1,2],[3,1],[4,0],[0,5],[5,6]],[4,5]))