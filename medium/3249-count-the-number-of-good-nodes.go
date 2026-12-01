// LeetCode 3249. Count the Number of Good Nodes — Medium
// https://leetcode.com/problems/count-the-number-of-good-nodes/
// Submission 2206950617 — Accepted, Go
//
// My thinking: same idea as the Python version — root the tree
// at 0, then work bottom-up so each child's subtree size is
// known before its parent. A node is good when all its children
// have equal subtree sizes, and leaves count as good.

func countGoodNodes(edges [][]int) int {
    n := len(edges) + 1
    adj := make([][]int, n)
    for _, e := range edges {
        a, b := e[0], e[1]
        adj[a] = append(adj[a], b)
        adj[b] = append(adj[b], a)
    }
    parent := make([]int, n)
    for i := range parent {
        parent[i] = -1
    }
    parent[0] = -2
    order := []int{0}
    for i := 0; i < len(order); i++ {
        x := order[i]
        for _, y := range adj[x] {
            if parent[y] == -1 {
                parent[y] = x
                order = append(order, y)
            }
        }
    }
    size := make([]int, n)
    for i := range size {
        size[i] = 1
    }
    good := 0
    for i := len(order) - 1; i >= 0; i-- {
        x := order[i]
        childSize := -1
        ok := true
        for _, y := range adj[x] {
            if parent[y] == x {
                if childSize == -1 {
                    childSize = size[y]
                } else if size[y] != childSize {
                    ok = false
                }
                size[x] += size[y]
            }
        }
        if ok {
            good++
        }
    }
    return good
}
