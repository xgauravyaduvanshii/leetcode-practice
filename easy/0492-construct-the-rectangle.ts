// LeetCode 492. Construct the Rectangle — Easy
// https://leetcode.com/problems/construct-the-rectangle/
// Submission 2213434687 — Accepted, TypeScript

// My thinking: Start from the square root of the area and step down until
// a width divides the area evenly, giving the closest length and width
// pair with length at least width.
function constructRectangle(area: number): number[] {
    let w = Math.floor(Math.sqrt(area));
    while (area % w !== 0) {
        w--;
    }
    return [area / w, w];
}
