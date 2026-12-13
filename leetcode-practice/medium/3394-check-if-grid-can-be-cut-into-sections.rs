// LeetCode 3394. Check if Grid can be Cut into Sections — Medium
// https://leetcode.com/problems/check-if-grid-can-be-cut-into-sections/
// Submission 2207292112 — Accepted, Rust
//
// My thinking: a horizontal cut is a y-line that no rectangle crosses, and
// a vertical cut is an x-line. I sort the rectangles by their y-intervals,
// merge the ones that overlap, and count the gaps between merged groups —
// each gap is a place a horizontal cut can go. Two gaps mean three groups,
// which is exactly two horizontal cuts with a rectangle in each section.
// I do the same for the x-intervals; either direction working is enough.
// Touching edges still leave a cut: if one rectangle ends at y=2 and the
// next starts at y=2, the line y=2 cuts between them.

impl Solution {
    pub fn check_valid_cuts(n: i32, rectangles: Vec<Vec<i32>>) -> bool {
        fn can_cut(mut intervals: Vec<(i32, i32)>) -> bool {
            // True when the intervals split into at least 3 groups, i.e.
            // there are at least two cut lines between them.
            intervals.sort();
            let mut groups = 1;
            let mut end = intervals[0].1;
            for (s, e) in intervals.into_iter().skip(1) {
                if s >= end {
                    groups += 1;
                    if groups >= 3 {
                        return true;
                    }
                }
                end = end.max(e);
            }
            false
        }

        let xs: Vec<(i32, i32)> = rectangles.iter().map(|r| (r[0], r[2])).collect();
        let ys: Vec<(i32, i32)> = rectangles.iter().map(|r| (r[1], r[3])).collect();
        let _ = n;
        can_cut(xs) || can_cut(ys)
    }
}
