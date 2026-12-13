// LeetCode 2861. Maximum Number of Alloys — Medium
// https://leetcode.com/problems/maximum-number-of-alloys/
// Submission 2205453169 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — for one
// composition, making m alloys costs the shortfall of each
// metal (need minus stock) times its price, and it is feasible
// only within budget. Feasibility only gets harder as m grows,
// so I binary-search the most alloys per composition and keep
// the best over all of them.
function maxNumberOfAlloys(n: number, k: number, budget: number, composition: number[][], stock: number[], cost: number[]): number {
    const can = (comp: number[], m: number): boolean => {
        let total = 0;
        for (let j = 0; j < n; j++) {
            const need = comp[j] * m - stock[j];
            if (need > 0) {
                total += need * cost[j];
                if (total > budget) return false;
            }
        }
        return true;
    };
    let ans = 0;
    for (const comp of composition) {
        let lo = 0, hi = 1000000000;
        while (lo < hi) {
            const mid = Math.floor((lo + hi + 1) / 2);
            if (can(comp, mid)) lo = mid;
            else hi = mid - 1;
        }
        ans = Math.max(ans, lo);
    }
    return ans;
};
