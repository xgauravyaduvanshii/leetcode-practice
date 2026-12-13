// LeetCode 401. Binary Watch — Easy
// https://leetcode.com/problems/binary-watch/
// Submission 2213400803 — Accepted, TypeScript

// My thinking: Try every hour from 0 to 11 and every minute from 0 to 59,
// keeping only the pairs whose total number of set bits equals the number
// of LEDs turned on, formatted with a zero-padded minute.
function readBinaryWatch(turnedOn: number): string[] {
    const result: string[] = [];
    const bits = (n: number): number => {
        let c = 0;
        while (n > 0) {
            c += n & 1;
            n >>= 1;
        }
        return c;
    };
    for (let h = 0; h < 12; h++) {
        for (let m = 0; m < 60; m++) {
            if (bits(h) + bits(m) === turnedOn) {
                result.push(`${h}:${m < 10 ? "0" : ""}${m}`);
            }
        }
    }
    return result;
}
