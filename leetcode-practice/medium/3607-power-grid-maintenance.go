// LeetCode 3607. Power Grid Maintenance — Medium
// https://leetcode.com/problems/power-grid-maintenance/
// Submission 2207873855 — Accepted, Go (671/671)
//
// My thinking: same idea as the Python version — connectivity
// never changes, taking a station offline does not split its
// grid, so I union all connections once and give every component
// a min-heap of its station ids, all initially online. Query
// [2, x] just marks x offline (the stale id stays in the heap).
// Query [1, x] answers x itself if x is online; otherwise I pop
// offline ids from the top of x's component heap until the
// smallest online station surfaces, or the heap empties and the
// answer is -1. Each station is pushed once and popped at most
// once, so the total heap work is O((c + q) log c).
import "container/heap"

// intHeap is a min-heap of station ids for one power grid.
type intHeap []int

func (h intHeap) Len() int            { return len(h) }
func (h intHeap) Less(i, j int) bool  { return h[i] < h[j] }
func (h intHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *intHeap) Push(x interface{}) { *h = append(*h, x.(int)) }
func (h *intHeap) Pop() interface{} {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[:n-1]
	return x
}

func processQueries(c int, connections [][]int, queries [][]int) []int {
	parent := make([]int, c+1)
	for i := range parent {
		parent[i] = i
	}
	var find func(x int) int
	find = func(x int) int {
		for parent[x] != x {
			parent[x] = parent[parent[x]]
			x = parent[x]
		}
		return x
	}
	for _, e := range connections {
		ru, rv := find(e[0]), find(e[1])
		if ru != rv {
			parent[ru] = rv
		}
	}
	heaps := make(map[int]*intHeap)
	for x := 1; x <= c; x++ {
		r := find(x)
		h, ok := heaps[r]
		if !ok {
			h = &intHeap{}
			heaps[r] = h
		}
		heap.Push(h, x)
	}
	online := make([]bool, c+1)
	for i := range online {
		online[i] = true
	}
	ans := []int{}
	for _, q := range queries {
		typ, x := q[0], q[1]
		if typ == 2 {
			online[x] = false
			continue
		}
		if online[x] {
			ans = append(ans, x)
			continue
		}
		h := heaps[find(x)]
		for h.Len() > 0 && !online[(*h)[0]] {
			heap.Pop(h)
		}
		if h.Len() == 0 {
			ans = append(ans, -1)
		} else {
			ans = append(ans, (*h)[0])
		}
	}
	return ans
}
