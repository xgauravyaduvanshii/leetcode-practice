// LeetCode 4085. Find Root of a Colored Tree — Medium
// https://leetcode.com/problems/find-root-of-a-colored-tree/
// Submission 2209463746 — Accepted, Swift
//
// My thinking: same idea as the Python version — rooting the tree
// orients every edge from parent to child, and the color pattern
// forces each edge to step to the next color in the R -> B -> W
// cycle, so an edge's direction is fixed by its endpoint colors — an
// edge joining equal colors already rules the whole instance out.
// The root is then the unique node with no incoming edge; it needs
// degree <= 2 (its children are all its neighbours), and every other
// node needs exactly one incoming edge. If there is not exactly one
// such root, or any node has two incoming edges, no root works.
class Solution {
    func findColoredRoot(_ edges: [[Int]], _ colors: String) -> Int {
        let n = colors.count
        var indeg = [Int](repeating: 0, count: n)
        var deg = [Int](repeating: 0, count: n)
        let arr = Array(colors)
        let nxt: [Character: Character] = ["R": "B", "B": "W", "W": "R"]
        for e in edges {
            let u = e[0], v = e[1]
            deg[u] += 1
            deg[v] += 1
            let cu = arr[u], cv = arr[v]
            if cu == cv { return -1 }
            if nxt[cu] == cv {
                indeg[v] += 1
            } else {
                indeg[u] += 1
            }
        }
        let roots = (0..<n).filter { indeg[$0] == 0 }
        if roots.count != 1 { return -1 }
        let r = roots[0]
        if deg[r] > 2 { return -1 }
        if indeg.contains(where: { $0 > 1 }) { return -1 }
        return r
    }
}
