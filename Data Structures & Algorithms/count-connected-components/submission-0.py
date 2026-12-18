class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        components = 0
        stack = [i for i in range(n)]
        visited = set()
        neighbors = [set() for _ in range(n)]
        for edge in edges:
            i = edge[0]
            j = edge[1]
            neighbors[i].add(j)
            neighbors[j].add(i)


        def dfs(curr):
            if curr in visited:
                return
            visited.add(curr)
            for neighbor in neighbors[curr]:
                dfs(neighbor)

        
        while stack:
            curr = stack.pop()
            if curr not in visited:
                components += 1
                dfs(curr)
            
        return components