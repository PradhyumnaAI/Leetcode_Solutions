class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = {}
        out_deg = {}
        in_deg = {}
        
        # 1. Build adjacency list and compute in/out degrees
        for u, v in pairs:
            if u not in adj:
                adj[u] = []
            adj[u].append(v)
            
            out_deg[u] = out_deg.get(u, 0) + 1
            in_deg[v] = in_deg.get(v, 0) + 1
            
        # 2. Identify the starting node
        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg.get(node, 0) == 1:
                start_node = node
                break
                
        # 3. Hierholzer's Algorithm (Iterative DFS to avoid recursion limit)
        stack = [start_node]
        reversed_path = []
        
        while len(stack) > 0:
            curr = stack[-1]
            if curr in adj and len(adj[curr]) > 0:
                next_node = adj[curr].pop()
                stack.append(next_node)
            else:
                reversed_path.append(stack.pop())
                
        # 4. Reverse path and construct pairs
        reversed_path.reverse()
        result = []
        for i in range(len(reversed_path) - 1):
            result.append([reversed_path[i], reversed_path[i + 1]])
            
        return result