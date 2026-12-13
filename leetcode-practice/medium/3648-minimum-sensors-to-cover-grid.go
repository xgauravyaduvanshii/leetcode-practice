// LeetCode 3648. Minimum Sensors to Cover Grid — Medium
// https://leetcode.com/problems/minimum-sensors-to-cover-grid/
// Submission 2208022355 — Accepted, Go (917/917)
//
// My thinking: same idea as the Python version — a sensor with
// range k covers every cell within Chebyshev distance k, a
// square of side 2k+1 centred on the sensor. Each sensor covers
// at most 2k+1 rows and at most 2k+1 columns, so at least
// ceil(n / (2k+1)) sensors are needed along the rows and
// ceil(m / (2k+1)) along the columns, and a regular grid of
// that spacing achieves it. The answer is the product of the
// two, with integer ceiling division. O(1) time and space.
func minSensors(n int, m int, k int) int {
	side := 2*k + 1
	return (n+side-1)/side * ((m + side - 1) / side)
}
