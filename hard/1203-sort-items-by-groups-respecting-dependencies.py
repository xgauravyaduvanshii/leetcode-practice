# LeetCode 1203. Sort Items by Groups Respecting Dependencies — Hard
# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/
# Submission 2200203794 — Accepted, Python3

from collections import defaultdict, deque


class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        # My thinking: sort the groups first, then the items
        # inside each group — two topological sorts, one nested
        # in the other, with ungrouped items in groups of one.
        # An empty group (no items) is skipped: its empty order
        # is valid, not a cycle — only a real cycle fails.
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1
        group_graph = defaultdict(list)
        group_indegree = {g: 0 for g in range(m)}
        for i in range(n):
            for before in beforeItems[i]:
                if group[before] != group[i]:
                    group_graph[group[before]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree):
            queue = deque([x for x, d in indegree.items() if d == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nxt in graph.get(node, []):
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == len(indegree) else None

        group_order = topo_sort(group_graph, group_indegree)
        if group_order is None:
            return []
        items_by_group = defaultdict(list)
        for i in range(n):
            items_by_group[group[i]].append(i)
        result = []
        for g in group_order:
            members = items_by_group[g]
            if not members:
                continue
            sub_graph = defaultdict(list)
            sub_indegree = {i: 0 for i in members}
            for i in members:
                for before in beforeItems[i]:
                    if group[before] == g:
                        sub_graph[before].append(i)
                        sub_indegree[i] += 1
            order = topo_sort(sub_graph, sub_indegree)
            if order is None:
                return []
            result.extend(order)
        return result
