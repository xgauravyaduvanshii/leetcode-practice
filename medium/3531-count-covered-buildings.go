// LeetCode 3531. Count Covered Buildings — Medium
// https://leetcode.com/problems/count-covered-buildings/
// Submission 2207685942 — Accepted, Go (634/634)
//
// My thinking: a building is covered when another building sits on
// each of its four sides — same row to the left and right, same
// column above and below. So for every row I only need the smallest
// and largest y, and for every column the smallest and largest x:
// a building at (x, y) is covered exactly when it lies strictly
// between its row's extremes and strictly between its column's
// extremes. Two passes over the buildings give both extremes, then
// one more pass counts the covered ones — O(buildings) time.

func countCoveredBuildings(n int, buildings [][]int) int {
    minY := make(map[int]int)
    maxY := make(map[int]int)
    minX := make(map[int]int)
    maxX := make(map[int]int)
    for _, b := range buildings {
        x, y := b[0], b[1]
        if v, ok := minY[x]; ok {
            if y < v {
                minY[x] = y
            }
            if y > maxY[x] {
                maxY[x] = y
            }
        } else {
            minY[x] = y
            maxY[x] = y
        }
        if v, ok := minX[y]; ok {
            if x < v {
                minX[y] = x
            }
            if x > maxX[y] {
                maxX[y] = x
            }
        } else {
            minX[y] = x
            maxX[y] = x
        }
    }
    ans := 0
    for _, b := range buildings {
        x, y := b[0], b[1]
        if minY[x] < y && y < maxY[x] && minX[y] < x && x < maxX[y] {
            ans++
        }
    }
    return ans
}
