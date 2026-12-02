// LeetCode 3608. Minimum Time for K Connected Components — Medium
// https://leetcode.com/problems/minimum-time-for-k-connected-components/
// Submission 2207875860 — Accepted, Rust (587/587)
//
// My thinking: same idea as the Python version — removing edges
// with time <= t leaves exactly the edges with time > t, so the
// component count is non-decreasing in t and only changes at
// edge times. I work backwards: sort the edges by time
// descending and add them back group by group with a union-find.
// Before adding the group with time T, the DSU holds precisely
// the edges with time > T, so its component count is the count
// at time T — if it is already >= k, T is a candidate, and later
// (smaller) T groups overwrite it, leaving the smallest such T.
// After all groups are added the DSU is the full graph, whose
// count is the count at time 0: if that is already >= k the
// answer is 0. A candidate always exists when the full-graph
// count is < k, because before the largest-time group is added
// the DSU is empty and the count is n >= k.
struct DSU {
    parent: Vec<usize>,
    size: Vec<usize>,
    components: usize,
}

impl DSU {
    fn new(n: usize) -> Self {
        DSU {
            parent: (0..n).collect(),
            size: vec![1; n],
            components: n,
        }
    }

    fn find(&mut self, x: usize) -> usize {
        let mut root = x;
        while self.parent[root] != root {
            root = self.parent[root];
        }
        let mut cur = x;
        while self.parent[cur] != root {
            let next = self.parent[cur];
            self.parent[cur] = root;
            cur = next;
        }
        root
    }

    fn union(&mut self, a: usize, b: usize) {
        let ra = self.find(a);
        let rb = self.find(b);
        if ra == rb {
            return;
        }
        let (big, small) = if self.size[ra] >= self.size[rb] {
            (ra, rb)
        } else {
            (rb, ra)
        };
        self.parent[small] = big;
        self.size[big] += self.size[small];
        self.components -= 1;
    }
}

impl Solution {
    pub fn min_time(n: i32, mut edges: Vec<Vec<i32>>, k: i32) -> i32 {
        edges.sort_by_key(|e| -e[2]);
        let mut dsu = DSU::new(n as usize);
        let mut ans: Option<i32> = None;
        let mut i = 0;
        while i < edges.len() {
            let t = edges[i][2];
            if dsu.components >= k as usize {
                ans = Some(t);
            }
            while i < edges.len() && edges[i][2] == t {
                dsu.union(edges[i][0] as usize, edges[i][1] as usize);
                i += 1;
            }
        }
        if dsu.components >= k as usize {
            return 0;
        }
        ans.unwrap()
    }
}
