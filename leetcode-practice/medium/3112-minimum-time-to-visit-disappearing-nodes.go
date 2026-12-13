// LeetCode 3112. Minimum Time to Visit Disappearing Nodes — Medium
// https://leetcode.com/problems/minimum-time-to-visit-disappearing-nodes/
// Submission 2206704536 — Accepted, Go
//
// My thinking: same idea as the Python version — Dijkstra with
// the extra rule that a node may only be entered strictly before
// it disappears, so relaxations to v need arrival < disappear[v];
// unreached nodes stay -1.

import "container/heap"

type item struct {
	t    int
	node int
}
type minHeap []item

func (h minHeap) Len() int            { return len(h) }
func (h minHeap) Less(i, j int) bool  { return h[i].t < h[j].t }
func (h minHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)         { *h = append(*h, x.(item)) }
func (h *minHeap) Pop() any {
	old := *h
	n := len(old)
	it := old[n-1]
	*h = old[:n-1]
	return it
}

func minimumTime(n int, edges [][]int, disappear []int) []int {
	adj := make([][][2]int, n)
	for _, e := range edges {
		u, v, l := e[0], e[1], e[2]
		adj[u] = append(adj[u], [2]int{v, l})
		adj[v] = append(adj[v], [2]int{u, l})
	}
	ans := make([]int, n)
	for i := range ans {
		ans[i] = -1
	}
	ans[0] = 0
	h := &minHeap{{t: 0, node: 0}}
	heap.Init(h)
	for h.Len() > 0 {
		cur := heap.Pop(h).(item)
		if cur.t != ans[cur.node] {
			continue
		}
		for _, nb := range adj[cur.node] {
			v, l := nb[0], nb[1]
			nt := cur.t + l
			if nt < disappear[v] && (ans[v] == -1 || nt < ans[v]) {
				ans[v] = nt
				heap.Push(h, item{t: nt, node: v})
			}
		}
	}
	return ans
}
