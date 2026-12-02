// LeetCode 3537. Fill a Special Grid — Medium
// https://leetcode.com/problems/fill-a-special-grid/
// Submission 2207691514 — Accepted, TypeScript (11/11)
//
// My thinking: same idea as the Python version — the ordering rule
// is recursive, so fill a square by splitting it into four
// half-size quadrants and recursing in the order top-right,
// bottom-right, bottom-left, top-left, handing each quadrant the
// next block of numbers. A 1x1 square is the base case: it just
// takes the one number it is given.

function specialGrid(n: number): number[][] {
    const size = 1 << n;
    const grid: number[][] = Array.from({ length: size }, () => new Array<number>(size).fill(0));
    const fill = (r: number, c: number, s: number, start: number): void => {
        if (s === 1) {
            grid[r][c] = start;
            return;
        }
        const h = s / 2;
        const q = h * h;
        fill(r, c + h, h, start);
        fill(r + h, c + h, h, start + q);
        fill(r + h, c, h, start + 2 * q);
        fill(r, c, h, start + 3 * q);
    };
    fill(0, 0, size, 0);
    return grid;
};
