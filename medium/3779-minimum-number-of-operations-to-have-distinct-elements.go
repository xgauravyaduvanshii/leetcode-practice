// LeetCode 3779. Minimum Number of Operations to Have Distinct Elements — Medium
// https://leetcode.com/problems/minimum-number-of-operations-to-have-distinct-elements/
// Submission 2208441638 — Accepted, Go (728/728)
//
// My thinking: the array becomes distinct exactly when every
// duplicate pair has been removed, and one operation deletes the
// first three elements. A duplicate pair at positions i < j survives
// only while i is still in the array, so the last pair to disappear
// is the one whose earlier index is largest — call it m. I need
// enough operations to delete past index m, which is m // 3 + 1;
// if no value repeats at all, zero operations are needed.
func minOperations(nums []int) int {
    last := make(map[int]int)
    secondLastMax := -1
    for i, x := range nums {
        if prev, ok := last[x]; ok {
            if prev > secondLastMax {
                secondLastMax = prev
            }
        }
        last[x] = i
    }
    if secondLastMax == -1 {
        return 0
    }
    return secondLastMax/3 + 1
}
