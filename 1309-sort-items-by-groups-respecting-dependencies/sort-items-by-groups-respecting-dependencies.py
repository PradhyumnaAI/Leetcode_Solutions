class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # Step 1: Give every ungrouped (-1) item its own unique virtual group ID
        total_groups = m
        for i in range(n):
            if group[i] == -1:
                group[i] = total_groups
                total_groups += 1

        # Step 2: Build adjacency lists and in-degree arrays for items and groups
        item_adj = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_adj = [[] for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                if group[prev] != group[curr]:
                    group_adj[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper: Kahn's algorithm using a list + pointer queue
        def topo_sort(num_nodes: int, adj: list[list[int]], indegree: list[int]) -> list[int]:
            queue = []
            for node in range(num_nodes):
                if indegree[node] == 0:
                    queue.append(node)

            order = []
            head = 0
            while head < len(queue):
                u = queue[head]
                head += 1
                order.append(u)

                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        queue.append(v)

            return order if len(order) == num_nodes else []

        # Step 3: Sort groups and items independently
        sorted_groups = topo_sort(total_groups, group_adj, group_indegree)
        if not sorted_groups:
            return []

        sorted_items = topo_sort(n, item_adj, item_indegree)
        if not sorted_items:
            return []

        # Step 4: Group the sorted items into buckets and flatten by sorted group order
        grouped_items = [[] for _ in range(total_groups)]
        for item in sorted_items:
            grouped_items[group[item]].append(item)

        result = []
        for g in sorted_groups:
            for item in grouped_items[g]:
                result.append(item)

        return result
        